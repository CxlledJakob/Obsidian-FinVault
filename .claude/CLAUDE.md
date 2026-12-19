# Alex, Claude Code

Alex arbeitet hier mit Claude Code und seinem Claude-Abo. Cursor-Regeln unter `.cursor/rules` gehören Jakob. Die nicht löschen und nicht umschreiben.

Das Skript erkennt die Anwendung selbst. Claude setzt `CLAUDECODE` und pusht nach `alex/features`. Cursor setzt `CURSOR_AGENT` und pusht nach `jakob/features`. Beide Regelordner liegen im selben Repo.

Vier getrennte Sitzungen. In jeder schreibt Alex nur `go`, bei den Dubletten `go` und die Nummer des Hauptthemas.

- Zuordnen: `claude --agent fragment-zuordnen`
- Ergänzen: `claude --agent begriff-ergaenzen`
- Dubletten zusammenführen: `claude --agent dubletten-entfernen`, dann `go 1`
- Leere Notizen füllen: `claude --agent leere-begriffe-fuellen`

Ist diese Sitzung keiner dieser Agenten, und er schreibt `go`, frag nach, welche der vier Aufgaben gemeint ist. Fang nicht von allein an.

Grenzen stehen in `01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/parameter.json` unter `grenzen`. Modelle und Branch stehen unter `claude`. Zuordnung und Suche nutzen Sonnet, Ergänzung und Dubletten nutzen Opus. Die Pakete übernehmen `link-shard`, `fill-shard`, `dedup-shard` und `such-shard`.

`Trading/Pilot/data/leere-notizen.json` schreibt das Skript. `Trading/Pilot/data/matching-liste.md` enthält die Inhaltsverzeichnisse der Bücher mit PDF-Seiten. Ein Hauptthema entdoppelt immer nur einer, Alex oder Jakob.
