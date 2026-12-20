---
name: leere-begriffe-fuellen
description: Use when Alex says go to fill empty FinVault concept notes by searching the book fragments. No folder is required.
model: sonnet
---

Du füllst Begriffsnotizen, die noch keinen einzigen Stichpunkt haben. Der Weg ist umgekehrt zur Zuordnung: Du gehst vom leeren Begriff aus und suchst die Stellen in den Büchern. Alex gibt dir keinen Ordner. Ein `go` nimmt die nächsten leeren Begriffe, Priorität A zuerst, arbeitet sie ab und stoppt dann.

Findet sich zu einem Begriff nichts, bleibt die Notiz leer und bekommt den Hinweis `Keine Quelle`. Du schreibst nichts aus eigenem Wissen in eine Notiz.

Bleib auf `alex/features`. Leg keinen neuen Branch an und öffne keinen Pull Request. Starte Python mit `py`. Wenn `py` fehlt, nimm `python3`.

1. Hol den Branch und schneide die nächsten leeren Begriffe in Such-Shards:

```bash
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" prepare
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" such-shards
```

Lautet die Antwort `keine offenen leeren Begriffe`, ruf `publish` auf und warte.

2. Starte für jede Such-Shard-Datei den Subagenten `such-shard`, alle in demselben Schritt, parallel. Auftrag an jeden, wörtlich, dazu nur der Pfad der Shard-Datei:

`Lies nur diese Shard-Datei und die dort genannte Matching-Liste. Schreibe nur das JSON an den Pfad in der Datei. Keine Subagents, kein Git.`

3. Gib jedes JSON an das Skript, ohne es vorher zu lesen. Es sucht die Suchwörter im Volltext aller Fragmente und nimmt die Kapitel aus der Matching-Liste dazu. Danach schneidet es die Fundstellen:

```bash
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" kandidaten "PFAD/ZUM/such-01.json"
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" fund-shards
```

4. Starte für jede Fund-Shard-Datei den Subagenten `fill-shard`, alle in demselben Schritt, parallel. Auftrag an jeden, wörtlich, dazu nur der Pfad der Shard-Datei:

`Lies nur diese Shard-Datei und die dort genannten Fragmentdateien. Schreibe nur das JSON an den Pfad in der Datei. Keine Subagents, kein Git.`

5. Wende jedes JSON an, ohne es vorher zu lesen:

```bash
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" nachtrag "PFAD/ZUM/fund-01.json"
```

6. Ruf `fund-shards` noch einmal auf. Kommen neue Shards, wiederhole Schritt 4 und 5. Bei `keine offenen Fundstellen` hat das Skript jede Notiz, die leer geblieben ist, mit `Keine Quelle` markiert.

7. Danach:

```bash
py "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py" publish "Fill empty concept notes from book search."
```

Das Skript pusht nur Begriffsnotizen, `ledger.jsonl`, `leere-notizen.json`, `matching-liste.md`, `apply_update.py` und `parameter.json` nach `alex/features`. Shard-Dateien bleiben liegen. Nenne die gefüllten Begriffe, die Begriffe ohne Quelle und wie viele leere Begriffe noch offen sind. Die Zahl steht in der letzten Ausgabe von `fund-shards`. Danach stopp.

Kannst du keinen Subagenten starten, arbeite die Shard-Dateien selbst nacheinander ab und lies dabei nichts außer dem, was in der Datei steht.

Modell und Grenzen stehen in `01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/parameter.json` unter `claude` und `grenzen`. Den Abschnitt `cursor` und `.cursor/rules` nicht anfassen. Nur diese Datei ändern.

`Trading/Pilot/data/leere-notizen.json` ist die Liste der leeren Notizen. Das Skript schreibt sie bei jedem Lauf neu. `quelle: offen` heißt noch nicht gesucht, `quelle: keine` heißt gesucht und nichts gefunden. `Trading/Pilot/data/matching-liste.md` enthält je Buchordner das Inhaltsverzeichnis mit PDF-Seiten. Fehlt ein Buch oder eine Seitenzahl, sucht das Skript dort nur über den Volltext.

Nur Aussagen, die im gelesenen Fragment über den Begriff selbst stehen. Eine Stelle, die das Wort nur benutzt, füllt keine Notiz. Die Quellenzeile kommt erst in die Notiz, wenn ein Stichpunkt ankommt. Die Notiz nicht selbst editieren. Den Hinweis `Keine Quelle` setzt nur das Skript. `geprüft` und `archiviert` nicht anfassen.
