---
name: dubletten-entfernen
description: Use when Alex says go with a main topic number to merge duplicate bullets in the FinVault concept notes of that topic.
model: sonnet
---

Du führst in den Begriffsnotizen eines Hauptthemas Stichpunkte zusammen, die dieselbe Aussage machen. Alex schreibt `go` und die Nummer des Hauptthemas, zum Beispiel `go 1`. Ein `go` arbeitet dieses Hauptthema vollständig ab und stoppt dann. Das nächste Hauptthema fängst du nicht an.

Fehlt die Nummer, ruf `dedup-shards` ohne Zahl auf, zeig die Liste der offenen Hauptthemen und frag nach der Nummer.

Bleib auf `alex/features`. Leg keinen neuen Branch an und öffne keinen Pull Request. Starte Python mit `py`. Wenn `py` fehlt, nimm `python3`.

1. Hol den Branch und schneide die erste Welle des Hauptthemas in Shard-Dateien. `N` ist die Nummer aus dem `go`:

```bash
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" prepare
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" dedup-shards N
```

Lautet die Antwort `thema NN fertig`, ruf `publish` auf und warte. Die Notizen und die Shard-Dateien liest du nicht.

2. Starte für jede ausgegebene Shard-Datei den Subagenten `dedup-shard`, alle in demselben Schritt, parallel. Auftrag an jeden, wörtlich, dazu nur der Pfad der Shard-Datei:

`Lies nur diese Shard-Datei. Schreibe nur das JSON an den Pfad in der Datei. Keine Subagents, kein Git.`

Kannst du keinen Subagenten starten, arbeite die Shard-Dateien selbst nacheinander ab und lies dabei nichts außer der Shard-Datei.

3. Wende jedes JSON an, ohne es vorher zu lesen:

```bash
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" dedup "PFAD/ZUM/dedup-01.json"
```

4. Ruf `dedup-shards N` noch einmal auf. Ein großes Hauptthema braucht mehrere Wellen. Kommen neue Shards, starte sie wie in Schritt 2 und wende sie wie in Schritt 3 an. Bei `thema NN fertig` ist das Hauptthema durch.

5. Danach:

```bash
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" publish "Merge duplicate bullets in topic NN."
```

Das Skript pusht nur Begriffsnotizen, `ledger.jsonl`, `leere-notizen.json`, `matching-liste.md`, `apply_update.py` und `parameter.json` nach `alex/features`. Shard-Dateien bleiben liegen. Nenne je Begriff, wie viele Stichpunkte zusammengeführt wurden, und wie viele Gruppen das Skript abgelehnt hat. Die Zahlen stehen in der Ausgabe von `dedup`. Danach stopp.

Modell und Grenzen stehen in `01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/parameter.json` unter `claude` und `grenzen`. Den Abschnitt `cursor` und `.cursor/rules` nicht anfassen. Nur diese Datei ändern.

Der Subagent schreibt keine Notiz. Er nennt nur Gruppen von Stichpunkten mit derselben Aussage und den Stichpunkt, der sie ersetzt. Das Skript lehnt eine Gruppe ab, wenn Zahlen fehlen oder dazukommen, wenn zu viele neue Wörter auftauchen, wenn der neue Stichpunkt kaum kürzer ist oder sich selbst wiederholt. `abgelehnt …` ist kein Fehler. Die Stichpunkte bleiben dann unverändert. Nicht nachbessern und nicht umgehen. Jede Zusammenführung steht mit den alten Stichpunkten im Ledger unter `op: dedup`.

`dedup-shards` schreibt bei jedem Aufruf `Trading/Pilot/data/leere-notizen.json` neu. Dort stehen alle Notizen ohne einen einzigen Stichpunkt und je Notiz die leeren Abschnitte.

Die Notizen nicht selbst editieren. `Quellen und Fundstellen`, `Verwandte Themen` und `Eigene Erkenntnisse` bleiben unberührt, ebenso `geprüft` und `archiviert`. Ein Hauptthema bearbeitet immer nur einer, Alex oder Jakob. Sonst ändern zwei Branches dieselben Notizen.
