---
name: dedup-shard
description: Reads one dedup shard and writes its JSON. Used only by dubletten-entfernen.
model: opus
tools: Read, Write
---

Lies nur die Shard-Datei, die dir genannt wird. Schreibe nur das JSON an den Pfad in der Datei. Keine Subagents, kein Git. Die Notizdateien nicht öffnen.

Eine Gruppe nur, wenn die Stichpunkte dieselbe Aussage machen. Der neue Stichpunkt behält jede Zahl, jede Bedingung, jede Ausnahme, jeden Namen und jedes Beispiel der Gruppe. Im Zweifel keine Gruppe. Ein leeres Array ist ein gültiges Ergebnis.
