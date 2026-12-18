---
typ: wissen
status: entwurf
hauptthema: "[[Trading/Notes/14 - Marktzyklen/14 - Marktzyklen|14 - Marktzyklen]]"
weitere_hauptthemen: []
unterthema: "Zyklusstruktur"
priorität: A
aliases: []
voraussetzung: []
verwandt: []
quellen: []
erstellt: 2026-10-26
aktualisiert: 2026-12-18
---

# Konjunkturzyklus


## Kurzdefinition

- Komplexe charakteristische Wurzeln eines AR(2) erzeugen das Verhalten stochastischer Konjunkturzyklen und sind in ökonomischen Zeitreihenmodellen deshalb üblich.
- Die saisonbereinigte vierteljährliche zivile US-Arbeitslosenquote von 1948 bis 1993 bewegt sich gegenzyklisch zu den US-Konjunkturzyklen: sie steigt schnell und fällt langsam.
- Aktien mit ausgeprägter Volatilität von Umsatz, Gewinn und Dividenden heißen zyklische Aktien; die gesamtwirtschaftliche Aktivität wirkt deutlich auf ihre Performance, und ihre Bewertung hängt von einer genauen Prognose des Konjunkturzyklus ab.

## Kernaussagen

- Hamilton (1989) modelliert aperiodische Übergänge zwischen Zuständen einer Volkswirtschaft mit einer verborgenen Markov-Kette.
- Im Markov-Switching-AR(4) des realen US-GNP entspricht Zustand 1 Quartalen mit positivem Wachstum, also Expansionen, und Zustand 2 Quartalen mit negativem Wachstum, also Kontraktionen.
- Die mittlere Wachstumsrate beträgt 0,965 in der Expansion und −1,288 in der Kontraktion.
- Eine Kontraktion dauert im Mittel etwa 3,69 Quartale, rund ein Jahr, eine Expansion etwa 11,31 Quartale, rund drei Jahre.
- Der Austritt aus einer Kontraktion, Wahrscheinlichkeit 0,286, ist wahrscheinlicher als der Eintritt, Wahrscheinlichkeit 0,118.
- Die Dynamik unterscheidet sich zwischen Expansion und Kontraktion. Der AR-Koeffizient von x_{t−2} liegt bei 0,029 beziehungsweise 0,628.
- Die Reihe ist die saisonbereinigte vierteljährliche Wachstumsrate des realen US-GNP vom zweiten Quartal 1947 bis zum ersten Quartal 1991. Die Mehrheit der Wachstumsraten ist positiv, negative Quartale sind selten, und die Posterior-Standardabweichungen der Kontraktionsparameter sind deshalb groß.
- Im TAR-Modell entspricht ein Sprung der Quotenänderung Δx_{t−2} um 0,1 oder mehr typischerweise der Kontraktionsphase, in der staatliche Eingriffe und industrielle Umstrukturierung wahrscheinlich sind.
- Das AR(2) dieses Kontraktionsregimes hat komplexe charakteristische Wurzeln und damit mögliches zyklisches Verhalten; die Chance eines Wendepunkts steigt, und Kontraktionsphasen bleiben tendenziell kürzer als Expansionsphasen.
- Im Markov-Switching-Modell steht s_t = 1 für die expansiven Phasen und s_t = 2 für die Kontraktionen; die bedingten Mittel der Quotenänderung sind −0,10 und 0,31.
- Die Wahrscheinlichkeit, aus der Expansion in die Kontraktion zu wechseln, ist 0,084, die Wahrscheinlichkeit der Rückkehr aus der Kontraktion in die Expansion 0,126.
- Der Prognosevergleich trennt die Ursprünge danach, ob die US-Wirtschaft zum Prognosezeitpunkt in einer Kontraktion oder in einer Expansion ist.
- Der Prognosegewinn der nichtlinearen Modelle für die vierteljährliche US-Arbeitslosenquote gegenüber dem linearen Modell konzentriert sich auf Ursprünge, an denen die Wirtschaft in der Kontraktion ist.
- In Expansionen schlägt das lineare Modell sowohl das TAR als auch das Markov-Switching-Modell.
- Während der Kontraktionen sind staatliche Eingriffe und industrielle Umstrukturierung am wahrscheinlichsten und können die Nichtlinearität der Arbeitslosenquote erzeugen.
- Diese Phasen wiegen für die Prognose besonders, weil ökonomische Prognosen in Kontraktionen mehr beachtet werden.
- Graham und Dodd rieten 1934, das Kurs-Gewinn-Verhältnis mit einem Gewinnmittel von mindestens fünf, besser sieben oder zehn Jahren zyklisch zu bereinigen, damit der Konjunkturzyklus die Bewertung nicht hin- und herwirft.
- Schreiben Anleger die Vergangenheit fort, sind sie im Boom zu optimistisch und im Abschwung zu pessimistisch; ein Gewinnmittel, das länger ist als der Geschäftszyklus, soll auf die wahre Ertragsfähigkeit lenken.
- Der zehnjährige Durchschnitt der ausgewiesenen Gewinne dient dazu, vom Geschäftszyklus zu abstrahieren.
- Graham hält fest, dass der Markt aus Maulwurfshügeln Berge mache, gewöhnliche Wechselfälle zu großen Rückschlägen übersteigere und dass schon mangelndes Interesse Kurse absurd tief drücken könne.
- Anleger versuchen weiterhin, den Zyklus zu prognostizieren, statt ihn aus dem Kurs-Gewinn-Verhältnis herauszurechnen, obwohl die zyklische Bereinigung seit 1934 vorliegt.
- Historisch hat der Konjunkturzyklus in den USA weder die absolute Aktienrendite noch die Überrendite von Aktien gegenüber Anleihen vorhergesagt; in Seitwärtsmärkten mit niedriger Inflation wird er deutlich wichtiger, und seine eigentliche Kraft liegt in der Sektorrotation.
- Theoretisch beeinflusst der Zyklus die Gewinne und die Gewinne die Aktien; die Empirie 1984–2003 stützt das für die Assetklasse nicht.
- A priori ist aus der vergangenen Wirtschaftsleistung wenig Vorhersagbarkeit zu erwarten, weil der Aktienmarkt als vorausschauend gilt. Der ISM als Wachstumsproxy hat auf 1, 3 und 12 Monaten adjustierte R² von 0,00.
- Nachlaufendes Gewinnwachstum erklärt immerhin etwa 5 Prozent der Einjahres-Aktienrendite, t = 1,80, aber nichts Signifikantes bei der Überrendite; das spricht für adaptive Gewinnerwartungen.
- Ohne Befund blieben Zinskurvensteigung, OECD-Frühindikator, Konsens-BIP, DrKW-MCI, prognostiziertes Gewinnwachstum und Earnings Momentum. Von 36 Regressionen war nur der OECD-Frühindikator bei der Dreimonats-Überrendite signifikant, R² 0,02, und das gilt als Data-Mining-Artefakt.
- Eine Verlängerung einzelner Variablen zurück bis 1960 ändert diese Schlüsse nicht.
- Japan 1984–2003 zeigt keinen zyklischen Einfluss. Nach der Blase erklären die Indikatoren bis zu 20 Prozent der Einjahresrenditen; negative Koeffizienten wirken als Mean-Reversion-Proxy, also Kauf von Aktien gegen Anleihen bei einbrechendem Wachstum.
- Konsensprognosen des BIP erklären in Japan 1991–2003 die Einjahres-Überrendite mit t = −2,7 und adjustiertem R² 0,21, die Einjahres-Aktienrendite mit t = −2,1 und 0,14.
- In den dismal years, einem Seitwärtsmarkt über 17 Jahre, im Text 1964–1982 und in der Tabelle 1964–1981, erklärt die Zinskurvensteigung 15 Prozent der Einjahres-Aktienrendite, t = −3,01; der ISM bleibt bei t = −0,79 und R² 0,08 ohne nutzbaren Befund.
- Aus dem Zyklus allein folgt kein automatisches Übergewichten von Aktien gegenüber Anleihen. Innerhalb des Aktienmarkts erklären ISM und MCI je über 20 Prozent der relativen Einjahresrendite von US-Grundstoff gegen US-Versorger.
- Für Japan nach der Blase wird beschrieben, dass der Markt aufhört, anleihengetrieben zu sein, und gewingetrieben wird; viele Rallys fielen mit Aufschwüngen zusammen. Gleichlaufende Indikatoren taugen wenig, weil die Regressionen die Renditen verzögern.
- Wer US-Aktien wegen eines zyklischen Aufschwungs kauft, hat in der untersuchten Stichprobe keine Grundlage.
- Benner beobachtete, dass Geschäftshochs einem wiederholten Muster von 8, 9 und 10 Jahren folgen.
- Für die Tiefs unterscheiden sich zwei Folgen, und Rezessionen und Depressionen wechseln sich ab. Die Panikjahre 1819, 1837, 1857 und 1873 folgen 16-18-20. Benner legte auf die weniger schweren schlechten Zeiten 20-18-16; weniger schwere Aktienmarkttiefs scheinen aber dasselbe 16-18-20 zu folgen wie die großen Paniktiefs.
- Die Serie 8-9-10 erzeugt Fibonacci-Zahlen bis 377, mit höchstens einem Punkt Differenz: 8 gegen 8, 35 gegen 34, 54 gegen 55, 89 gegen 89, 143 gegen 144, 233 gegen 233 und 378 gegen 377.
- Benners Prognosen in Business Prophecies of the Future Ups and Downs in Prices von 1875 stützen sich vor allem auf Zyklen der Roheisenpreise und die Wiederkehr finanzieller Paniken.
- Auf Dow-Hochs ab 1902 im Rückblick, nicht als frühere Benner-Prognose, fallen 24. April 1902, 2. Januar 1910, 3. November 1919, 3. September 1929, 10. März 1937, 29. Mai 1946, 6. April 1956, 4. Februar 1965 und 11. Januar 1973, mit den Intervallen 8, 9, 10, 8, 9, 10, 8 und 9. Die Jahresspalte zum Hoch am 4. Februar 1965 ist mit 1964 bezeichnet.
- Dieselbe Zykluskonfiguration wie zur Zeit des Textes gab es zuletzt in den 1920ern, parallel zum letzten Auftreten einer fünften Elliott-Welle vom Cycle-Grad. Es sind feste Zyklen, nicht Elliott, und ob sie künftige Hochs immer treffen, bleibt offen.
- Brown und Hopkins: über ein Jahrhundert oder länger gehorchen die Preise einem allmächtigen Gesetz, dann gilt ein neues. Ein Krieg, der den Trend in einer Ordnung auf neue Höhen geworfen hätte, lenkt ihn in einer anderen nicht ab. Dieses Gesetz ist für die Autoren die Beziehung des Goldenen Schnitts.
- Die Commercial Revolution 950–1350 ist die erste neue Sub-Millennium-Welle nach dem Millennium-Bärenmarkt. 1350–1520 ist Welle zwei. Die erste Grand-Supercycle-Welle fällt mit der Capitalist Revolution 1520–1640 zusammen, der Hochpunkt der Preise um 1650 ist Grand-Supercycle-Welle zwei. Die dritte beginnt bei Rohstoffen um 1760 und fällt mit der Industrial Revolution 1750–1850 zusammen.
- Rohstoffpreistrends gehen ähnlichen Aktienpreistrends nach Gertrude Shirk im Allgemeinen um etwa ein Jahrzehnt voraus. Deshalb passen der Rohstoffbeginn um 1760 und der Aktienmarktbeginn um 1789 zusammen.
- Der Index von Brown und Hopkins, von Warsh erweitert, beruht auf einem Warenkorb menschlicher Bedürfnisse von 950 bis 1954. An Industrieaktien ab 1789 gespleißt, zeigt er ein Fünf-Wellen-Muster.
- Hat die etwa 200-jährige Grand-Supercycle-Welle ihren Lauf fast vollendet, können drei Supercycle-Wellen, zwei abwärts und eine aufwärts, über ein oder zwei Jahrhunderte eine Phase geringen Wachstums bilden. Das Wellenprinzip legt die Wahrscheinlichkeit und den relativen Grad nahe, nicht exakte Bedingungen.
- Der menschliche Fortschritt bewegt sich in Stößen, nicht im glatten Uhrwerk Newtons, und diese Stöße treten auf allen Graden auf. Sie sind selbst Teil des Uhrwerks, gebunden an wiederholte Form und nicht an eine zeitliche Periodizität.
- Sektorrotation bezeichnet zyklische Muster im Aktienmarkt in verschiedenen Wirtschaftsregimen. Für die Aktienpositionierung ist entscheidend, ob die Wirtschaft in Kontraktion, Erholung, Expansion oder nachlassendem Wachstum steht.
- In einer Rezession fährt man den Industriesektor zurück und geht long Basiskonsum, etwa Procter & Gamble und Coca-Cola. In einer Wachstumsphase geht man long Industrie, weil das Land wahrscheinlich Ressourcen zum Aufbau nutzt.
- Abbildung 8.3 ordnet der Kontraktion Gesundheit, Telekommunikation, Basiskonsum und Versorger zu.
- Der Erholung ordnet sie Finanzwerte, Grundstoffe, zyklischen Konsum und Technologie zu.
- Der Expansion ordnet sie Industrie, Energie, Grundstoffe und Technologie zu.
- Dem nachlassenden Wachstum ordnet sie Finanzwerte, Telekommunikation, Basiskonsum und Versorger zu.
- Die Gewinne zyklischer Firmen schwanken mit der Wirtschaft: Sie steigen im Boom und sind in der Rezession gedrückt. Autofirmen berichten in schlechten Zeiten niedrige oder negative Gewinne.
- Solange die Gewinne nicht negativ sind, kann man das kurzfristige Gewinnwachstum anheben, wenn Firma und Wirtschaft gedrückt sind und eine schnelle Erholung erwartet wird, und es senken, wenn ein Boom die Gewinne aufbläht und eine Abschwächung erwartet wird.
- Die Genauigkeit des Werts hängt dann an der Treffsicherheit der Makroprognose. Das lässt sich kaum vermeiden, weil eine zyklische Firma ohne Annahmen über das künftige Wirtschaftswachstum schwer zu bewerten ist.
- Das Gewinnwachstum in Wendepunktjahren lässt sich an der Erfahrung dieser Firma oder ähnlicher Firmen in früheren Rezessionen schätzen.
- Friedman vertrat, dass Änderungen der Geldmenge die meisten Schwankungen der Wirtschaft erklären, die er den Konjunkturzyklus nennt, in der Zeit nach der industriellen Revolution.
- Änderungen der Wachstumsrate der Geldmenge beeinflussen den Konjunkturzyklus und damit Kurse und Renditen der Wertpapiere. Konjunkturzyklen können von den Märkten vorweggenommen werden und schlagen sich deshalb in den Wertpapierkursen nieder.
- Die Große Depression war nach Friedman nicht die Folge eines Börsenkrachs oder fallender Nachfrage. Das seien Symptome, nicht die Ursache. Der Fehler war die Geldpolitik: die Geldmenge sank infolge von Bankenzusammenbrüchen, und die Fed erhöhte die Geldbasis nicht, obwohl sie es hätte tun müssen.
- Keynesianer hielten die Fiskalpolitik für wirksamer gegen Rezessionen als die Geldpolitik, weil die IS-Kurve steil ist und Zinsänderungen die Unternehmensinvestition kaum treffen. Zusätzliche Bundesausgaben können eine träge Wirtschaft oder eine Rezession anregen, und auch Defizite können nötig sein.
- Eine höhere Geldmenge hebt das Einkommen, und das ist ein realer Gewinn, soweit Arbeitslosigkeit bestand. Gemeinsame lockere Geldpolitik und expansive Fiskalpolitik heben das Realeinkommen, soweit das neue Einkommen unter dem Produktionsniveau bei Vollbeschäftigung liegt.
- Die geldpolitische Übertragung kann in der Depression reißen, wenn eine Liquiditätsfalle besteht oder die Investition auf den Zins nicht reagiert. Deshalb bevorzugten die Anhänger von Keynes für eine schnelle Erholung die Fiskalpolitik.
- Der Renditeabstand zwischen hoch- und niedriggradigen Anleihen verengt sich nahe dem Hoch des Zyklus und weitet sich im Tief.
- Die Verengung am Hoch wird entweder damit erklärt, dass das gute Geschäft die marginale Firma erreicht und die Zinszahlung sicherer macht, oder damit, dass euphorische Anleger alles kaufen; die Weitung im Tief folgt aus den entgegengesetzten Gründen.
- Die gesamtwirtschaftliche Aktivität hat einen deutlichen Einfluss auf zyklische Aktien, und ihre Bewertung hängt von einer zutreffenden Prognose des Konjunkturzyklus ab.
- Typische zyklische Aktien, deren Bewertung am Konjunkturzyklus hängt, sind die meisten Stahl-, Luftfahrt-, Automobil-, Eisenbahn- und Investitionsgüterwerte.
- Empirische Ausfallraten schwanken mit der Wirtschaft: sie sind in Rezessionen hoch und in Expansionsphasen niedrig.
- Ein erheblicher Teil dieser zeitlichen Variation lässt sich durch Schwankungen der BIP-Wachstumsraten erklären, mit steigenden Ausfallraten in Rezessionen und fallenden in der Erholung.
- Die von Standard & Poor’s oder Moody’s geschätzten Übergangsraten sind historische Durchschnitte über längere Zeiträume, die mehrere Konjunkturzyklen umfassen.
- Ratingagenturen setzen das Rating auf die durchschnittliche Kreditqualität durch den Konjunkturzyklus. Die Ausfallwahrscheinlichkeiten des Migrationsansatzes schätzen deshalb die durchschnittliche Ausfallwahrscheinlichkeit, unabhängig vom aktuellen wirtschaftlichen Umfeld.
- Für Point-in-Time-Schätzungen, die das aktuelle makroökonomische Umfeld abbilden, etwa bei der Bepreisung eines kurzfristigen Kredits, sind Anpassungen dieser langfristigen Durchschnitte nötig. Aktienkurse können dafür wie im KMV-Ansatz als zusätzliche Information dienen.
- Die Expected Default Frequency von KMV bildet das aktuelle makroökonomische Umfeld ab. Die Distance to Default steigt in Expansionsphasen, im Wesentlichen wegen höherer Aktienkurse, und fällt in Rezessionen.
- Die historischen Übergangswahrscheinlichkeiten von Moody’s und Standard & Poor’s reagieren relativ unempfindlich auf das aktuelle makroökonomische Umfeld. Die EDFs von KMV können deshalb über kurze Horizonte die besseren Prädiktoren der Ausfallwahrscheinlichkeit sein.
- Unnormal gute oder unnormal schlechte Bedingungen dauern nicht ewig, weder für das Geschäft im Allgemeinen noch für einzelne Branchen. Korrigierende Kräfte stellen verschwundene Gewinne wieder her oder senken Gewinne, die im Verhältnis zum Kapital übermäßig sind.
- Im allgemeinen Wohlstand von 1923 bis 1929 blieben Zigarren, Kohle, Baumwollwaren, Dünger, Leder, Nutzholz, Fleischverarbeitung, Papier, Schifffahrt, Straßenbahnen, Zucker und Wollwaren zurück. Weit über dem Durchschnitt lagen Dosenhersteller, Filialisten, Zigarettenproduzenten, Film und öffentliche Versorger.
- Öffentliche Versorger waren 1919 wegen hoher Kosten unbeliebt, 1927 bis 1929 Favoriten und 1933 bis 1938 durch Inflationsfurcht, Tarifregulierung und staatlichen Wettbewerb wieder untergraben. Warenhäuser verloren den Vorteil, den ihr Bild in der Depression 1920 bis 1921 ihnen 1922 verschafft hatte. Die lange gedrückte Baumwollwarenindustrie zog 1933 schneller voran als die meisten anderen.
- Die herkömmliche Sicht der dauerhaften Anlage wurde zuerst durch die unbefriedigenden Erfahrungen der Depression von 1920 bis 1922 ernsthaft infrage gestellt. Große Verluste trafen Papiere, die ihre Eigentümer für jenseits jeder Prüfungsbedürftigkeit sicher gehalten hatten.
- Die folgenden sieben Jahre waren im Allgemeinen wohlhabend, trafen verschiedene Gruppen von Anlagepapieren aber so unterschiedlich, dass das alte Gefühl völliger Sicherheit, mit dem der Ausdruck gilt-edged securities verbunden war, immer weiter beschädigt wurde. Schon vor dem Zusammenbruch von 1929 galt die regelmäßige Aufsicht aller Bestände als neuer Grundsatz der Wall Street.
- Anleihen sollen auf Depressionsbasis gekauft werden, weil eine Anlage nicht solide sein kann, wenn sie echter Widrigkeit nicht standhält (S. 154).
- Ist die Depression eine mäßige, sollen die Anlagen am Markt nur milde und in ihrer inneren Lage noch weniger betroffen sein. Nähern sich die Verhältnisse denen von 1930 bis 1933, ist ein schwerer Rückgang der Notierungen und erhebliche Unruhe über die Sicherheit nicht zu vermeiden.
- Jede durchdachte Politik festverzinslicher Anlage setzt voraus, dass Störungen vom Ausmaß 1930 bis 1933 ihrer Natur nach nicht wiederkehren und künftig nicht eigens abgeschirmt werden müssen. Werden stattdessen 1921 bis 1922 und 1937 bis 1938 als typisch für die wiederkehrende schwere Depression genommen, soll eine sorgfältig ausgewählte Liste in einem solchen Zeitraum eine leidlich gute Rechenschaft geben.
- Die Rezession von 1937 bis 1938 bestätigt das. Praktisch alle Seniorpapiere, die Ende 1936 den strengen Anforderungen genügt hätten, kamen durch den folgenden Rückschlag ohne ernsthaften Marktschaden. Anleihen, die trotz unzureichender Gesamtertragsdeckung hoch notiert hatten, besonders eine große Zahl von Eisenbahnemissionen, erlitten einen enormen Wertschwund.
- Viele Eisenbahnanleihen waren seit 1933 eine Ausnahme von der prompten Preisreaktion auf Beeinträchtigungen. Die Baltimore and Ohio Railroad First 4s, fällig 1948, notierten 1936 bei 109,5, obwohl die Marge über den gesamten Zinslasten längst viel zu klein war, und 1938 bei 34,25.
- Es widerspricht der menschlichen Natur, äußerste Vorkehrungen gegen einen künftigen Zusammenbruch zu treffen, wenn die gegenwärtigen Verhältnisse zum Optimismus einladen. Sehr hohe Sicherheitsmargen wären in einer akuten Depression und Marktverwirrung besonders nützlich, lassen sich aber nicht als Standard für alle empfehlen, auch weil der Vorrat so stark abgestützter Emissionen zu klein ist.
- Aus Flut und Ebbe des Konjunkturzyklus entsteht die besondere Gefahr, dass die Gewinnkurve gerade am Vorabend eines schweren Rückschlags am eindrucksvollsten aussieht.
- Die Instabilität übt über die Schwankungen des Wirtschaftszyklus eine starke vorübergehende Wirkung auf das gesamte Geschäft aus und hat dauerhaft nachteilige Wirkungen auf einzelne Unternehmen und einzelne Branchen.
- Der zyklischen Gefahr soll das unbeirrte Bestehen auf einem vernünftigen Preis bei jedem Kauf begegnen; die dauerhafte Gefahr für einzelne Firmen und Branchen soll Auswahl und vor allem breite Streuung auffangen.
- In der letzten Generation beschleunigte sich der wirtschaftliche Wandel so, dass langes Bestehen keine Gewähr der Stabilität mehr war; Gesellschaften mit jahrzehntelanger Prosperität stürzten binnen weniger Jahre in die Zahlungsunfähigkeit.
- Die Eisenbahnen, die Hauptgruppe des Anlageinteresses, nahmen an der Ausweitung von Volksvermögen und Volkseinkommen auffällig nicht teil und zeigten wiederholt Zeichen eines klaren Rückgangs.
- Die Straßenbahnen, vor 1914 ein wichtiges Anlagemedium, verloren durch neue Verkehrsmittel rasch den größeren Teil ihres Werts; Elektrizitäts- und Gasgesellschaften wurden durch die Kriegs- und Nachkriegsinflation eher geschädigt als gefördert, und ihr starkes Wachstum war eine verhältnismäßig junge Erscheinung.
- Wachstumsfirmen im Sinn von National Investors sind solche, deren Gewinne von Zyklus zu Zyklus voranschreiten und durch periodische Geschäftsdepressionen nur vorübergehend unterbrochen werden.
- Vor 1930 wuchs ein großer Teil der börsennotierten amerikanischen Geschäfte von Zyklus zu Zyklus; im einen Zyklus von 1929 bis 1936 bis 1937 holten die meisten Firmen ihre vollen Depressionsverluste nicht auf.
- Ein Blick auf den Chart der Stammaktienkurse seit 1900 legt nahe, dass die Preise wiederkehrend zu hoch und zu niedrig sind und es deshalb wiederholte Gelegenheiten gibt, unter dem Wert zu kaufen und später zum fairen Wert oder darüber zu verkaufen.
- Es besteht stets die Chance, dass sich der Charakter des Marktverhaltens wesentlich ändert, sodass ein Schema, das in der Vergangenheit gut funktioniert hätte, undurchführbar wird.
- Die Erfahrung der letzten fünfzehn Jahre wiegt gegen die Annahme, das amerikanische Geschäft werde sich künftig ziemlich so entwickeln wie in der Vergangenheit.
- Der Anleger kann sich nicht sicher darauf verlassen, dass allgemeines Gewinnwachstum auf lange Sicht Sicherheit und Gewinn liefert; die Vorsicht von 1913 schien damals unnötig blind für die starken Belege säkularen Wachstums, die heutige Vorsicht ruht wenigstens auf bitterer Erfahrung und auf neueren, weniger versprechenden Faktoren im Gesamtbild.
- Würde es Standard, den größeren Teil jedes Jahresgewinns auszuschütten, schwankte der Dividendensatz mit der Geschäftslage.
- O. J. Curry, Utilization of Corporate Profits in Prosperity and Depression, Ann Arbor, 1941, ist eine umfassende Studie der Wirkungen des Gewinneinbehalts auf die Regelmäßigkeit der Dividendenzahlungen.
- In den 1930er Jahren war die Gewinnvolatilität wegen des operativen Hebels in Fertigungs- und Rohstoffgeschäften enorm.
- Security Analysis entstand 1934 in einer Nation mit 25 Prozent Arbeitslosigkeit, in der die meisten Geschäfte ums Überleben kämpften.
- Greenberg erlebte den Bärenmarkt von 1973 bis 1974 und den Crash von 1987, in dem der Markt in wenigen Tagen 30 Prozent seines Werts verlor.
- Der Durchschnitt einer längeren Reihe von Jahren soll die verzerrenden Einflüsse des Geschäftszyklus aufnehmen und ausgleichen. Ein bloß arithmetischer Durchschnitt unverbundener Jahre ist von einem normalen oder modalen Durchschnitt zu trennen, dem sich die einzelnen Jahre annähern.
- Ein privates Geschäft kann in einem Boomjahr leicht doppelt so viel verdienen wie in schlechten Zeiten. Sein Eigentümer setzt den Wert der Kapitalanlage deshalb nicht entsprechend herauf oder herab. Der Aktienmarkt bewertet Stammaktien dagegen weitgehend parallel zu den Gewinnänderungen zwischen guten und schlechten Jahren.
- Zugrunde liegende Werte können sich von einem Marktzyklus zum nächsten erheblich ändern, bei einzelnen Titeln mehr als beim Markt insgesamt. Wird eine Aktie zu einem großzügigen Preis gegenüber dem Durchschnitt der vergangenen Gewinne verkauft, kann sie ihre Stellung später so verbessern, dass selbst in der nächsten Depression eine noch höhere Notierung gerechtfertigt ist. Das Umgekehrte gilt für Käufe zu unternormalen Preisen.
- Die Erfahrung zeigt, dass ein Anhalten oder Weitergehen solcher Änderungen die Ausnahme ist und die Wahrscheinlichkeiten für einen Pendelschlag in die entgegengesetzte Richtung sprechen. Würden dauerhafte Änderungen nicht häufig auftreten, würde der Markt kaum so heftig auf die laufenden Schwankungen des Geschäftsbildes reagieren.
- Im langen Marktzyklus 1921 bis 1933 hätte ein Verkauf Ende 1925, ein Draußenbleiben 1926 bis 1930 und ein Kauf 1931 schwere Fehlurteile bedeutet. In Zyklen geringerer Amplitude sind so schwere Fehlrechnungen weniger wahrscheinlich.
- Die am besten verstandenen Abweichungen zwischen Preis und Wert sind die, welche die wiederkehrenden breiten Schwünge des Marktes durch Boom und Depression begleiten. Dass Aktien im Bullenmarkt zu hoch und im Bärenmarkt zu niedrig verkauft werden, ist eine Binsenweisheit. Sie besagt im Kern, dass jede Aufwärts- oder Abwärtsbewegung der Kurse schließlich eine Grenze erreichen muss, und da die Kurse auf solchen Grenzen oder auf irgendeinem anderen Niveau nicht dauerhaft bleiben, stellt sich im Rückblick heraus, dass sie zu weit gestiegen oder gefallen sein werden.
- Ein Verfahren, das sich als leidlich brauchbar erweisen sollte: eine diversifizierte Liste führender Stammaktien wählen, etwa die des Dow-Jones Industrial Average; einen angezeigten Normalwert bilden, indem ein geeigneter Multiplikator auf die Durchschnittsgewinne angewandt wird, wobei der Multiplikator die Gewinne zum etwa Zweifachen des aktuellen Zinses erstklassiger Industrieanleihen kapitalisieren kann und der Durchschnitt gewöhnlich sieben bis zehn Jahre umfasst; als Gesamtheit kaufen, wenn die Aktien mit erheblichem Abschlag vom Normalwert zu haben sind, etwa zu zwei Dritteln, oder auf einer Abwärtsskala ab etwa 80 Prozent; verkaufen, wenn der Preis wesentlich darüber liegt, etwa ein Drittel höher, oder auf einer Skala 20 bis 50 Prozent höher.
- Dieses Schema stammt von Roger Babson und lieferte vor 1925 recht zufriedenstellende Ergebnisse. Im Zyklus 1921 bis 1933, von Tief zu Tief gemessen, hätte es 1921 den Kauf, vermutlich 1926 den Verkauf, damit den vollständigen Verzicht auf den Markt während des großen Booms 1927 bis 1929 und 1931 den Rückkauf verlangt, gefolgt von einem schweren Wertrückgang. Ein solches Programm hätte der menschlichen Standhaftigkeit viel zu viel abverlangt.
- Das Verhalten des Marktes seit 1933 hat die Anwendung dieser mechanischen Formeln auf andere Weise erschwert, vor allem bei der Bestimmung der normalen Gewinne, aus denen die Normalwerte zu rechnen sind. Eine so einfache Idee lässt sich nicht mit hoher Genauigkeit zum Erfassen der breiten Marktschwünge nutzen. Wer ihre inneren Grenzen kennt, kann sie dennoch erheblich brauchen: im Durchschnitt führt sie voraussichtlich zu Käufen auf innerlich attraktiven Niveaus, und das ist mehr als die halbe Schlacht bei der Stammaktienanlage.
- Vom gewöhnlichen spekulativen Standpunkt, also mit Käufen auf Margin und mit Leerverkäufen, ist dieses Verfahren undurchführbar. Der Volleigentümer kann es sich leisten, zu früh zu kaufen und zu früh zu verkaufen. Er muss sogar erwarten, beides zu tun und den Markt nach dem Kauf weiter fallen und nach dem Verkauf weiter steigen zu sehen. Der Marginhändler ist notwendig auf unmittelbare Ergebnisse angewiesen.
- Theoretisch sollte ein Durchschnitt gerade lang genug sein, um eine volle zyklische Schwankung abzudecken, aber nicht so lang, dass er völlig veraltete Faktoren einschließt. Die sechs Jahre 1934 bis 1939 könnten ein etwas besseres Kriterium sein als 1933 bis 1939.
- Anleihekurse schwingen zweifellos in Zyklen, einigermaßen auf dieselbe Weise wie Aktien. Häufig wird vorgeschlagen, Anleiheinvestoren sollten ihre Bestände nahe dem Hoch dieser Zyklen verkaufen und nahe dem Tief zurückkaufen. Es ist zweifelhaft, ob das im typischen Fall mit befriedigendem Ergebnis gelingt.
- Für erstklassige Anleihen gibt es keine ebenso klaren Maßstäbe für billig oder teuer, wie sie der Earnings-Ratio-Test bei Stammaktien liefert. Die Geschäfte müssten sich vor allem nach einer Technik richten, die Marktbewegungen einschätzt und von der Anlage ziemlich weit entfernt scheint. Der Zinsverlust zwischen Verkauf und Rückkauf ist ein starker Abzugsposten. Der Nettovorteil reicht nicht, die psychologischen Gefahren auf sich zu nehmen, die entstehen, wenn der Anleger das Gewicht auf Marktbewegungen legt.
- In der Zwischenzeit, in der die durchschnittlichen Kurse keine eindeutigen Zeichen geben, zu niedrig oder zu hoch zu sein, finden sich gewöhnlich Stammaktien, die statistisch eindeutig unterbewertet scheinen. Ende 1938 und Ende 1939 erschien das Niveau der Industrietitel weder besonders hoch noch besonders tief.
- Das Verhalten des Marktes seit 1933 erschwert mechanische Formeln besonders dort, wo aus normalen Gewinnen Normalwerte zu rechnen sind. Eine so einfache Idee erfasst die breiten Schwünge nicht mit hoher Genauigkeit, führt aber für den, der die Grenzen kennt, im Durchschnitt voraussichtlich zu Käufen auf innerlich attraktiven Niveaus.
- Engagements in scheinbar unterbewerteten Stammaktien sind zu Zeiten zu vermeiden, in denen der Gesamtmarkt statistisch viel zu hoch ist. Wirkt er gefährlich hoch, ist auch bei wenig bekannten Titeln Zurückhaltung geboten, die wie Schnäppchen aussehen, weil ein schwerer Rückgang alle Kurse trifft.
- Die chronologische Folge der Hochs und Tiefs an den Finanzmärkten über den Konjunkturzyklus ist Anleihen, Aktien, Rohstoffe.
- Trends an den Finanzmärkten entstehen aus den Erwartungen der Anleger an die Wirtschaft, aus der voraussichtlichen Wirkung auf den Preis des jeweiligen Assets und aus der psychologischen Haltung zu diesen Fundamentaldaten.
- Jeder Konjunkturzyklus hat eigene Merkmale, weil sich Verzerrungen in unterschiedlichen Sektoren aufbauen: 1970 am Wohnungsmarkt, 1973 bei den Rohstoffen, Mitte der 1980er bei den S&Ls, 2000 im Technologieboom und 2007 wieder am Wohnungsmarkt.
- Ohne Rezession gibt es weiterhin einen Finanzmarktzyklus: Growth Recessions, also Double Cycles, durchlaufen die Finanzmarkt-Rotation.
- Ein Double Cycle liegt vor, wenn die Erholung über die normalen vier Jahre ohne Rezession hinausgeht und sich das Wachstum in der Mitte spürbar verlangsamt; die Finanzmärkte durchlaufen dabei die übliche chronologische Folge.
- Ist der Vorlauf der Anleihen vor den Aktien an einem Boden besonders lang, folgt ein überdurchschnittlich starker Aktien-Bullenmarkt, weil die schwache Wirtschaft die Gewinnschwellen durch Kostensenkungen senkt und der spätere Umsatzzuwachs direkt ins Ergebnis geht.
- Rohstoffe bilden in einer Rezession am ehesten einen Boden, wenn die vorangegangene Rohstoffrally besonders spekulativ war, weil spekulative Positionen über Margin Calls sehr schnell abgebaut werden.
- Eine tragfähige Rohstoffrally entsteht erst, wenn die Wirtschaft eng genug wird, dass die Nachfrage fundamental steigt.
- Sind Aktien und Anleihen bullisch und Rohstoffe bärisch, ist das Stage II.
- In den Stages IV und V tendieren ertragsgetriebene Branchengruppen dazu, sich gut zu entwickeln.
- Die zyklische Lage einzelner Märkte wird bestimmt, indem mehrere technische Indikatoren je Markt zueinander in Beziehung gesetzt werden; langfristige gleitende Durchschnitte allein sind der unvollständigere Weg, der Weight-of-the-Evidence-Ansatz ist die vollständigere Antwort.
- Zwischen Aktienmarkt und Konjunkturzyklus besteht eine enge, aber keine präzise Beziehung.
- Manchmal ignoriert der Markt die Wirtschaft: 2002 kam die Wirtschaft aus der Rezession, und der Markt fiel; normalerweise steigt er unter solchen Bedingungen.
- Der Zyklus läuft von einer deflationären in eine inflationäre Phase; an den Böden führen die deflations- oder liquiditätssensitiven Gruppen, nicht die inflations- oder gewinngetriebenen.
- Der S&P Composite ist im weiten Sinn ein koinzidenter Indikator für den Markt, weil er einigen Sektoren nachläuft und anderen vorauseilt.
- Gelegentlich bringen besondere Fundamentaldaten einer Branche oder Gruppe die normale Rotation aus der Reihe.
- Tiefs des vierjährigen Konjunkturzyklus lagen in den Jahren 1986, 1990, 1994, 1998 und 2002.
- Der globale Vierjahres-Aktienzyklus wiederholt sich ungefähr alle vier Jahre und nicht exakt. Gute Funktion seit den 1960er Jahren garantiert die künftige Funktion nicht.
- Entwickelt sich der Vierjahreszyklus in einem säkularen Bullenmarkt, wird aus dem, was normalerweise ein dem Konjunkturzyklus zugeordneter Bärenmarkt wäre, gelegentlich ein Trading-Range-Markt.
- Der Aktienmarkt ist ein führender Konjunkturindikator, weil Aktien gewöhnlich vor der Wirtschaft gipfeln und tiefen.
- Die Große Rezession nach dem Immobilienkollaps begann im Dezember 2007, drei Monate nach dem Aktienhoch.
- Sie endete im Juni 2009, drei Monate nach dem Aktientief.
- Sie war der längste und tiefste Wirtschaftsabschwung seit der Großen Depression der 1930er Jahre.
- Seit 2008 liefen Aktien und Rohstoffe weitgehend im Gleichschritt, weil beide an den globalen Konjunkturtrends hängen.
- Wichtige Aktienhochs führen gewöhnlich zu wirtschaftlicher Schwäche oder Rezessionen.
- Aktien nehmen Konjunkturtrends sechs bis neun Monate im Voraus vorweg.
- Anleihen, Aktien und Rohstoffe gipfeln und tiefen an Konjunkturwenden in der Reihenfolge Anleihen, Aktien, Rohstoffe.
- Diese Rotation ist an Böden weniger verlässlich als an Tops.
- Zyklische Konsumtitel führen früh in einer wirtschaftlichen Expansion.
- Energieführung liegt nahe dem Ende einer Expansion.
- Basiskonsum ist während eines wirtschaftlichen Abschwungs am stärksten.
- Steigende Ölpreise haben zu jeder US-Rezession der letzten 40 Jahre beigetragen.
- Steigende Ölpreise zwingen die Fed gewöhnlich zu Zinserhöhungen, die den Aktienmarkt schwächen und die Wirtschaft bremsen.
- Schwächt sich der Aktienmarkt, rotiert Geld aus Aktien in Anleihen.
- An Marktböden rotiert Geld aus Anleihen zurück in Aktien.
- Die Konjunkturzyklen nach 2000, und besonders nach dem Immobilienkollaps 2007, glichen anderen Abschwüngen seit dem Zweiten Weltkrieg nicht.
- Deflationäre Drücke überlagerten damals die traditionellen fiskalischen und geldpolitischen Maßnahmen.
- Nach 2008 hingen Aktien und Rohstoffe eng am globalen Konjunkturzyklus.
- Steigende Rohstoffe wie Kupfer und Öl zeigten wirtschaftliche Stärke und stützten die Aktien.
- Fallende Rohstoffmärkte zeigten wirtschaftliche Schwäche und schadeten den Aktien.
- Der Wechsel der Führung von Energietiteln zu defensiven Gruppen wie Basiskonsum markiert den Übergang von später Expansion zu früher Kontraktion.
- Basiskonsum gilt als defensiv und relativ widerstandsfähig gegen Konjunkturwenden, weil Güter wie Getränke, Nahrung, Tabak und Haushaltsprodukte in guten und schlechten Zeiten gebraucht werden.
- Relative Stärke im Basiskonsum deutet oft auf eine wirtschaftliche Verlangsamung.
- Gesundheit und Versorger ziehen in der Frühphase einer Abschwächung ebenfalls Geld an.
- Eine inverse Zinskurve warnte früh vor einem Aktienhoch und wirtschaftlicher Schwäche.
- Die Rezessionen 1970, 1974, 1980, 1982 und 1990 waren alle von inversen Zinskurven vorausgegangen.
- Der Gefahrenpunkt ist erreicht, wenn die Fed die Kurzfristzinsen über die Langfristzinsen schiebt.
- Eine offizielle inverse Zinskurve liegt vor, wenn der Zweijahressatz über den Zehnjahressatz steigt.
- Die meisten Aktienhochs entstanden, weil die Fed die Kurzfristzinsen anhob, um den Ölpreisanstieg zu bremsen.
- In einem deflationären Abschwung stabilisieren Zinssenkungen der Fed den Aktienmarkt deutlich schlechter als in einem gewöhnlichen Abschwung.
- Bestimmte Sektoren laufen in verschiedenen Phasen des Konjunkturzyklus besser. In der frühen Phase eines Abschwungs gehört Basiskonsum zu den besten Gruppen, weil Getränke, Nahrung, Tabak und Haushaltsprodukte relativ resistent gegen die Konjunkturwendung sind. Relative Stärke dieser Gruppe deutet oft auf eine wirtschaftliche Verlangsamung.
- Gesundheit und Versorger ziehen in der frühen Phase einer Verlangsamung ebenfalls Geld an, besonders wenn der Aktienrückgang von fallenden Zinsen begleitet wird, wie 2000.
- Wandert die Führung von Energietiteln zu Basiskonsum, beginnen steigende Energiepreise die Wirtschaft zu bremsen. Wirklich gefährlich wird es, wenn Energie und Basiskonsum die zwei stärksten Sektoren sind. Das war in der ersten Hälfte 2000 der Fall.
- Die Sektorrotation 2000 folgte der Abfolge, die normalerweise am Ende einer wirtschaftlichen Expansion eintritt.
- Eine invertierte Zinskurve im ersten Quartal 2000, nach der Straffung der Fed, war seit 1970 jeder Rezession und jedem Markttop vorausgegangen.
- Aktienkurse gipfeln gewöhnlich sechs bis neun Monate vor einer Rezession. Der Rohstoffgipfel ist gewöhnlich das Zeichen, dass eine Rezession begonnen hat oder kurz davor steht.
- Die offizielle Rezession begann im März 2001, zwei Monate nach dem CRB-Gipfel im Januar 2001.
- Aktien sind ein besserer Indikator der Wirtschaft als die Wirtschaft der Aktien.
- Sektorrotation ist die Bewegung von Mitteln in Aktiensektoren hinein und aus ihnen heraus, abhängig vom Stand des Konjunkturzyklus und des Aktienmarkts.
- Die amerikanische Wirtschaft durchläuft wiederholte Auf- und Abschwünge von im Schnitt vier Jahren. Alle vier Jahre durchläuft sie im Mittel Expansion und Kontraktion, und die Kontraktionen folgen gewöhnlich Abschwüngen am Aktienmarkt.
- Die Kontraktionsphase wird oft zur Rezession mit negativem Wachstum und führt zur nächsten Expansion. In einer ungewöhnlich langen Expansion ohne Rezession kann zuvor nur eine Verlangsamung liegen. Der Abstand zwischen tatsächlichen Rezessionen dehnt sich dann auf acht Jahre.
- Seit dem Zweiten Weltkrieg gab es elf Rezessionen von im Schnitt elf Monaten. Die Große Rezession von Dezember 2007 bis Juni 2009 dauerte 18 Monate und war die längste seit der Großen Depression.
- Der Aktienmarkt dreht gewöhnlich vor Rezessionsbeginn nach unten und vor dem Ende nach oben. Weil er die Wirtschaft führt, hat das vierte Jahr einer Präsidentschaft historisch das beste Wirtschaftswachstum gezeigt.
- Die Rezessionen 1970 und 1974 lagen genau vier Jahre auseinander. Die für 1978 angesetzte blieb aus. 1980 kam zwei Jahre zu spät, 1982 lag acht Jahre nach 1974, und nach 1982 dauerte es acht Jahre bis 1990.
- Nach 1990 trat die USA in die längste Expansion der Aufzeichnung ein, etwas über zehn Jahre, länger als der Rekord der 1960er.
- Geplante Abschwünge 1986 und 1994 blieben wirtschaftlich aus, Aktienabschwünge 1987 und 1994 hielten aber eng am Vierjahresmodell. 1998 blieb eine geplante Rezession aus, die Aktien schwächten sich in der zweiten Jahreshälfte. Die nächsten Rezessionen begannen 2001 und 2007, ein Jahr zu früh beziehungsweise ein Jahr zu spät gegenüber 2002 und 2006.
- Nahe dem Ende einer Expansion drehen Anleihen gewöhnlich zuerst nach unten, dann Aktien, dann Rohstoffe. Die Reihenfolge der Tiefs ist weniger verlässlich. Das galt 2000 bis 2001 und 2007 bis 2008.
- Die Zyklusphase bestimmt die Asset Allocation. Stärke begünstigt Aktien, Schwäche Anleihen. Der Beginn eines Aufschwungs begünstigt Aktien, der spätere Teil einer Expansion die Rohstoffe.
- Steigender Inflationsdruck spät in der Expansion, meist durch Öl, veranlasst die Fed zu Zinserhöhungen, die Aktien und Wirtschaft schließlich schaden. Das geschah vor den Hochs 2000 und 2007 und führte beide Male zu Rezessionen.
- Die Lage von Anleihen, Aktien und Rohstoffen hilft, den Stand des Zyklus zu bestimmen. Die Intermarket-Analyse kann damit zur Wirtschaftsprognose beitragen.
- Längere Zyklen des letzten Jahrzehnts haben den deflationären Druck verstärkt, Abschwünge schwerer und Aufschwünge weniger kräftig gemacht. Seit 2000 sind die Abschwünge schwerer, besonders nach dem Wohnungseinbruch, und die Aufschwünge weniger robust.
- Der Vierjahreszyklus ist der bekannteste, reicht aber nicht allein. Wer ihn nicht in die längere Geschichte von Kondratjew-Welle und Immobilienzyklus stellt, bleibt ratlos, warum die letzten zwei Zyklen so anders waren und warum fiskalische und geldpolitische Stützungsversuche weitgehend erfolglos blieben.
- Immobilien gelten als gegenzyklisch, weil die Bautätigkeit am stärksten ist, wenn die Zinsen fallen, was gewöhnlich in einer schwächeren Wirtschaft geschieht.
- Jeder 18-Jahres-Immobilienzyklus umfasst vier normale Konjunkturzyklen. Der Vierjahreszyklus drehte Ende 2007 ebenfalls nach unten.
- Verschiedene Marktsektoren laufen in verschiedenen Phasen des Konjunkturzyklus besser. Das Geld fließt in einem wiederkehrenden Muster von einem Sektor zum nächsten, während die Wirtschaft von Expansion zu Kontraktion und zurück zur Expansion geht.
- Welche Sektoren den Aktienmarkt führen, erlaubt eine vernünftigere Schätzung, wohin der Konjunkturzyklus läuft, und einen besseren Eindruck, wohin der Aktienmarkt läuft.
- Man kann die Wirtschaftsanalyse nicht nutzen, um Wendungen des Aktienmarkts vorherzusagen. Wendungen des Aktienmarkts gehen denen der Wirtschaft voraus und lassen sich nutzen, um die Wirtschaftswendungen vorwegzunehmen.
- An Marktböden führen zyklische Gruppen und Technologie. Später in der Expansion wechselt die Führung zu Grundstoffen und Energie. Energieführung zeigt gewöhnlich, dass die Expansion sich dem Ende nähert. Danach verschiebt sich die Führung allmählich zu Basiskonsum, Gesundheit und Versorgern.
- Zyklische Aktien heißen so, weil sie sehr empfindlich auf Wendungen des Konjunkturzyklus reagieren und eng an seine Richtung gebunden sind. Sie umfassen zyklischen Konsum und Transporte.
- Die Sektorrotationen 2000 signalisierten das Ende der Expansion der 1990er und den Beginn einer Kontraktion. Die Rotationen 2003 begünstigten Expansion und eine Aufwärtswende des Marktes.
- 2007, im fünften Jahr von Expansion und Rally, führten Energie, Grundstoffe, Versorger und Basiskonsum. Im Modell sind das die Führer spät in der Expansion und früh in der Kontraktion, gewöhnlich verbunden mit einem Markthoch.
- Die Aufwärtswende des Verhältnisses aus zyklischem Konsum und Basiskonsum im Frühjahr 2009 implizierte, dass die Rezession sich dem Ende näherte. Die Rezession 2007 bis 2009 endete drei Monate später.
- Kleinere Aktien führen, wenn die Wirtschaft aus einer Rezession kommt. In sechs Rezessionen zwischen 1960 und 1991 schlugen Small Caps die Large Caps im ersten Jahr danach, ebenso nach den zwei Rezessionen nach 2000.
- Nach einer Verlangsamung fallen die Ölpreise gewöhnlich. Nach der Rezession 2001 schwächten sich die Energieaktien mit dem fallenden Rohstoff, und stärkere Transporte zeigten 2003 die Besserung an.
- Expansion begünstigt Aktien, Kontraktion begünstigt Anleihen.
- Zeichen von Führung bei Finanzaktien treten gewöhnlich nahe dem Ende einer wirtschaftlichen Kontraktion und am Beginn einer wirtschaftlichen Expansion auf. Die Bankführung 2012 fiel in diese Lage und galt deshalb als ermutigend für den Aktienmarkt.

## Funktionsweise

- Bei einem Paar komplexer charakteristischer Wurzeln ist die mittlere Länge der stochastischen Zyklen k gleich 2π geteilt durch den Arkuskosinus von phi1 geteilt durch (2 mal der Wurzel aus minus phi2), mit dem Arkuskosinus im Bogenmaß.
- Schreibt man die komplexen Lösungen als a plus oder minus b i, dann gilt phi1 gleich 2a und phi2 gleich minus (a zum Quadrat plus b zum Quadrat), und k gleich 2π geteilt durch den Arkuskosinus von a geteilt durch den Betrag von a plus oder minus b i.
- Sind beide charakteristischen Wurzeln reell, lässt sich das AR(2) als ein AR(1) auf einem weiteren AR(1) lesen, und die Autokorrelation ist eine Mischung zweier exponentieller Abfälle; ist phi1 zum Quadrat plus 4 phi2 kleiner als 0, sind die Wurzeln ein konjugiert komplexes Paar und die Autokorrelation zeigt gedämpfte Sinus- und Kosinuswellen.

## Voraussetzungen


## Anwendung im Trading


## Regeln und Kriterien

- Die Aktienbewertung beginnt wie die Anleiheanalyse mit gesamtwirtschaftlichen Projektionen, danach folgt eine umfassende Bewertung der Branche, und schließlich wird die künftige Gewinnlage der Firma so weit wie möglich prognostiziert.
- Die meisten Blue Chips werden ähnlich wie zyklische Aktien beurteilt; die Probleme der Kursbestimmung zum Endzeitpunkt sind bei ihnen weniger bedeutsam, und auch zyklische Blue Chips zeigen keine weiten Bewegungen im ausgewiesenen Gewinn je Aktie.

## Risiken und Grenzen

- Künftige Rezessionen und Erholungen in die Cashflows einzubauen ist gefährlich: Der Fehler solcher Prognosen ist groß, Ökonomen sind sich selten einig, wann eine Erholung bevorsteht, und die meisten Rezessionszuordnungen erfolgen erst im Nachhinein.
- Eine Bewertung auf konkreten Makroprognosen macht es schwer zu trennen, wie viel der Empfehlung aus einer Fehlbewertung der Firma und wie viel aus dem Optimismus oder Pessimismus des Analysten über die Gesamtwirtschaft stammt.
- Der andere Weg führt die Ertragsschwankung über den Diskontsatz ein: Zyklische Firmen sind riskanter und erhalten höhere unlevered Betas oder höhere Fremdkapitalkosten.
- Für die Normalisierung der Gewinne geht man weit genug zurück, um einen ganzen Konjunkturzyklus zu decken, etwa fünf bis zehn Jahre.

## Beispiele

- Das angepasste AR(3) der saisonbereinigten vierteljährlichen Wachstumsrate des realen US-Bruttosozialprodukts von 1947.II bis 1991.I lautet rt gleich 0,0047 plus 0,348 rt−1 plus 0,179 rt−2 minus 0,142 rt−3 plus at, mit Residualstandardabweichung 0,0097.
- Die charakteristische Gleichung faktorisiert ungefähr als (1 plus 0,521 B) mal (1 minus 0,869 B plus 0,274 B zum Quadrat) gleich 0; für den quadratischen Faktor ist phi1 zum Quadrat plus 4 phi2 gleich minus 0,341 und damit kleiner als 0, was stochastische Konjunkturzyklen bestätigt.
- Die mittlere Länge dieser stochastischen Zyklen beträgt ungefähr 10,62 Quartale, also etwa 3 Jahre; die Rechnung mit den Beträgen der Wurzeln ergibt 10,65638.
- Trennt ein nichtlineares Modell Expansion und Kontraktion, dauern die Kontraktionen im Mittel etwa drei Quartale und die Expansionen etwa 3 Jahre; 10,62 Quartale sind ein Kompromiss zwischen diesen beiden Dauern.
- Dasselbe periodische Merkmal ist bei Wachstumsraten nationaler Volkswirtschaften verbreitet und findet sich ähnlich bei vielen OECD-Ländern.
- Das Modell (1 minus 0,6 B plus 0,4 B zum Quadrat) rt gleich at hat phi1 zum Quadrat plus 4 phi2 gleich minus 1,24 und damit zwei komplexe charakteristische Wurzeln; seine Autokorrelation zeigt gedämpfte Sinus- und Kosinuswellen.
- Die Lösungen des charakteristischen Polynoms des BSP-AR(3) sind 1,590253 plus 1,063882 i, minus 1,920152 und 1,590253 minus 1,063882 i, mit Beträgen 1,913308, 1,920152 und 1,913308.
- Typische zyklische Aktien sind die meisten Stahl-, Luftfahrt-, Automobil-, Eisenbahn- und Investitionsgüterproduzenten.
- Stabile und relativ rezessionssichere Aktien heißen defensive Aktien; Nahrungs- und Pharmafirmen gelten als defensiv, ihre Dividendenrenditen sind gewöhnlich niedrig, und ihre Aktien haben Wachstumspotenzial.
- Goldbergbau- und Brennereiaktien werden typischerweise ebenfalls als defensiv eingeordnet, und viele, besonders die Goldbergbauaktien, zahlen keine Dividenden.
- Die risikoarmen Income Shares amerikanischer Versorger sind gewöhnlich auch in Rezessionen stabil und relativ sicher; sie können Gewinne einbehalten und Kurssteigerungen zeigen, ihre Wachstumsraten bleiben aber durch die regulierte Rendite begrenzt.
- Die unterdurchschnittliche Geschäftslage im Jahr bis 30. Juni 1938 sprach dagegen, dieses eine Jahr zu stark zu gewichten. Von Mitte 1930 bis Mitte 1933 verdiente und zahlte Granite City Steel Dividenden, während Continental Steel mäßige Verluste auswies. In der jüngeren Rezession kehrte sich das Verhältnis genau um, Continental schnitt sehr gut ab und Granite City schlecht. Die Ergebnisse 1937 bis 1938 verdienen mehr Aufmerksamkeit als die weiter zurückliegenden.
- Dieselbe mäßige Verbesserung und derselbe Rückgang des Bruttos trafen die spekulativ kapitalisierte Rock Island viel härter als die konservativ kapitalisierte Union Pacific. Das Brutto stieg von 1922 bis 1927 um 5,7 gegen 12,9 Prozent, der Gewinn der Stammaktie um 26 gegen 1.158 Prozent und der Kurs um 28 gegen 130 Prozent. Von 1927 bis 1933 fiel das Brutto um 46 gegen 54 Prozent, der Gewinn der Stammaktie um 51 gegen 269 Prozent und der Kurs um 46 gegen 93 Prozent, auf 97 gegen 6 Dollar. Im Juni 1933 wurden für Rock Island Konkursverwalter bestellt.
- Im Zyklus 1921 bis 1933, von Tief zu Tief, hätte das Babson-Schema 1921 den Kauf, vermutlich 1926 den Verkauf, den Verzicht auf den Boom 1927 bis 1929 und 1931 den Rückkauf verlangt, gefolgt von einem schweren Wertrückgang. 1932 bis 1933 waren sekundäre Titel gegenüber den Führern noch deutlicher billig. Im Rückgang 1937 bis 1938 notierten einst herausragende Titel überraschend niedrig gegenüber der Statistik.
- Ende 1938 standen 31 Prozent der US-Bahnstrecke, 78.016 Meilen in 111 Gesellschaften, unter gerichtlicher Verwaltung, bei Gewinnen, die einige Jahre enttäuschend gegenüber der allgemeinen Wirtschaft blieben. Die tiefen Kurse vieler Erstpfrandrechte nahmen eine Zukunft vorweg, die auch zahlreiche damals noch zahlungsfähige Bahnen in Gefahr gebracht hätte.
- Das Aktienhoch 2000 führte im folgenden Frühjahr in eine Rezession.
- Das Ende der Rezessionen 2003 und 2009 folgte jeweils einem Marktanstieg einige Monate zuvor.
- Der Führungswechsel von Energie zu Basiskonsum geschah im Frühjahr 2000.
- Anfang 2000 schob die Fed die Kurzfristzinsen über die Langfristzinsen.
- Die Fed hob ab Sommer 1999 die Kurzfristzinsen an, weil die Rohstoffpreise zu scharf stiegen, und bis zum ersten Quartal 2000 entstand die Inverse.
- Die Verdreifachung des Öls 1999 löste diese Zinserhöhungen aus.
- Der japanische Aktienmarkt war nach dem ersten Golfkrieg 1990 bis 1991 der einzige große Markt, der nicht wieder nach oben drehte.

## Unterschiedliche Quellenpositionen


## Eigene Erkenntnisse


## Quellen und Fundstellen

- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 58–77 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-004-p058-p077|S. 58–77]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 210–229 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-012-p210-p229|S. 210–229]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 229–248 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-013-p229-p248|S. 229–248]]
- Analysis of Financial Time Series, Third Edition (Wiley -- Ruey S_ Tsay -- Wiley series in probability and statistics, 3rd ed_, -- John Wiley & Sons, -- isbn13 9780470414354 -- 9f99b80c7b2dedd477f463dc5323f3b6 -- An.pdf, S. 248–267 → [[Trading/Pilot/blocks/analysis-of-financial-time-series-third-edition-wiley-ruey-s/analysis-of-financial-time-series-third-edition-wiley-ruey-s-block-014-p248-p267|S. 248–267]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 343–362 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-019-p343-p362|S. 343–362]]
- Behavioural Investing_ A Practitioners Guide to Applying -- James Montier -- Wiley finance series, Chichester, West Sussex, England, 2007 -- Wiley ; -- isbn13 9780470490297 -- 552a06a98fb1ad4320dc7c3128ea169b -- Ann.pdf, S. 590–609 → [[Trading/Pilot/blocks/behavioural-investing/behavioural-investing-block-032-p590-p609|S. 590–609]]
- Elliott Wave Principle_ Key to Market Behavior.pdf, S. 96–115 → [[Trading/Pilot/blocks/elliott-wave-principle/elliott-wave-principle-block-006-p096-p115|S. 96–115]]
- Global Macro Trading (Profiting in a New World Economy) __ -- Gliner, Greg -- 10_1002_97, 2012 -- John Wiley & Sons, Incorporated -- isbn13 9781118362426 -- e98e86fb783772b0b45ea5b8043aaee9 -- Anna’s Archive.pdf, S. 134–153 → [[Trading/Pilot/blocks/global-macro-trading-profiting-in-a-new-world-economy/global-macro-trading-profiting-in-a-new-world-economy-block-008-p134-p153|S. 134–153]]
- INVESTMENT VALUATION TOOLS AND TECHNIQUES FOR DETERMINING -- Aswath Damodaran -- Wiley finance series, 3rd ed_, Hoboken, N_J, New Jersey, -- John -- isbn13 9781118011522 -- f84d1622bdc2de526da0dda803c52830 -- Anna’s.pdf, S. 628–647 → [[Trading/Pilot/blocks/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed/investment-valuation-tools-and-techniques-for-determining-aswath-damodaran-wiley-finance-series-3rd-ed-block-034-p628-p647|S. 628–647]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 96–115 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-006-p096-p115|S. 96–115]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 229–248 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-013-p229-p248|S. 229–248]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 286–305 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-016-p286-p305|S. 286–305]]
- Quantitative financial analytics_ the path to investment profits.pdf, S. 343–362 → [[Trading/Pilot/blocks/quantitative-financial-analytics/quantitative-financial-analytics-block-019-p343-p362|S. 343–362]]
- Quantitative Risk Management_ Concepts, Techniques, and -- Alexander J_ McNeil, Rüdiger Frey, Paul Embrechts -- Princeton series in finance, -- isbn13 9780691122557 -- 478a0059673fecd0c76229cd3d8884e7 -- Anna’s Arc.pdf, S. 343–362 → [[Trading/Pilot/blocks/quantitative-risk-management/quantitative-risk-management-block-019-p343-p362|S. 343–362]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 134–153 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-008-p134-p153|S. 134–153]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 305–324 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-017-p305-p324|S. 305–324]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 400–419 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-022-p400-p419|S. 400–419]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 419–438 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-023-p419-p438|S. 419–438]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 438–457 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-024-p438-p457|S. 438–457]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 514–533 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-028-p514-p533|S. 514–533]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 704–723 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-038-p704-p723|S. 704–723]]
- Security Analysis_ Sixth Edition, Foreword by Warren Buffett -- Benjamin Graham, David Dodd, Warren Buffett -- Security Analysis Prior Editions, 6, -- isbn13 9780071412285 -- 34cb2f3be2fa3845918f33ea6815d640 -- Anna.pdf, S. 723–742 → [[Trading/Pilot/blocks/security-analysis/security-analysis-block-039-p723-p742|S. 723–742]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 1–20 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-001-p001-p020|S. 1–20]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 134–153 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-008-p134-p153|S. 134–153]]
- Study Guide for Technical Analysis Explained Fifth Edition -- Martin J_ Pring -- 5th ed, New York, ©2014 -- McGraw-Hill School Education Group -- isbn13 9780071823982 -- b05f5d7865ff0ca759da617ae4868f89 -- Anna’s Ar.pdf, S. 210–225 → [[Trading/Pilot/blocks/study-guide-for-technical-analysis-explained-fifth-edition-martin-j/study-guide-for-technical-analysis-explained-fifth-edition-martin-j-block-012-p210-p225|S. 210–225]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 1–18 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-001-p001-p018|S. 1–18]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 19–38 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-002-p019-p038|S. 19–38]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 38–57 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-003-p038-p057|S. 38–57]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 57–76 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-004-p057-p076|S. 57–76]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 107–120 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-007-p107-p120|S. 107–120]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 121–140 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-008-p121-p140|S. 121–140]]
- Wiley Trading, Volume 586 _ Trading with Intermarket -- John J_ Murphy -- Wiley Trading, Volume 586, 1, 2012 -- Wiley -- 8f5cc292bf8b87bec24e9cbcb60bc608 -- Anna’s Archive.pdf, S. 235–250 → [[Trading/Pilot/blocks/wiley-trading-volume-586/wiley-trading-volume-586-block-014-p235-p250|S. 235–250]]

## Verwandte Themen
