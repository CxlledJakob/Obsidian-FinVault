"""Schreibt Marktübersicht.md und Kalender.md aus den Analystendateien.

Liest nur Kopfdaten und drei Abschnitte des Aktuellen Stands. Übernimmt Text
wörtlich, deutet keine Marken und braucht kein Sprachmodell.

    python3 marktuebersicht.py            schreibt beide Dateien
    python3 marktuebersicht.py self-test  prüft die Leseregeln
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

TRADING = Path(__file__).resolve().parents[2]
VAULT = TRADING.parent
BASE = TRADING / "Research" / "Analysten" / "The Long Investor"
OUT_DIR = BASE / "0 Übersicht"
SAMMEL = ["5 Markt & Makro", "6 Newsletter", "8 Sonstige", "9 Manuelle Prüfung"]
MAX_ZEILEN = 4
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
          "August", "September", "Oktober", "November", "Dezember"]

WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]")
QUELLDATUM = re.compile(r"\[\[[^\]|]*\|(\d{2})\.(\d{2})\.(\d{4})\]\]")
TERMIN_WORT = re.compile(r"(?i)\b(zahlen|quartalszahlen|q[1-4]-zahlen|quartalsbericht|earnings)\b")
TERMIN_DATUM = re.compile(
    r"(\d{1,2})\.(?:/\d{1,2}\.)?\s*(" + "|".join(MONATE) + r")(?:\s+(\d{4}))?")


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1].replace('\\"', '"')
    return value


def frontmatter(text: str) -> tuple[dict, str]:
    """Kopfdaten der obersten Ebene. Verschachtelte Blöcke werden übergangen."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end < 0:
        return {}, text
    data: dict = {}
    key = None
    for line in text[3:end].splitlines():
        if not line.strip():
            continue
        top = re.match(r"^([^\s\-#][^:]*):\s*(.*)$", line)
        if top:
            key, value = top.group(1).strip(), top.group(2).strip()
            if value.startswith("[") and value.endswith("]"):
                data[key] = [unquote(x) for x in value[1:-1].split(",") if x.strip()]
            else:
                data[key] = unquote(value)
        elif key and line.lstrip().startswith("- "):
            if not isinstance(data.get(key), list):
                data[key] = []
            data[key].append(unquote(line.lstrip()[2:]))
    return data, text[end + 4:]


def section(body: str, *titles: str) -> list[str]:
    for title in titles:
        m = re.search(rf"^## {re.escape(title)}[ \t]*\n(.*?)(?=^## |\Z)", body, re.S | re.M)
        if m:
            return [l.strip() for l in m.group(1).splitlines() if l.strip()]
    return []


def plain(line: str) -> str:
    """Wikilinks auf ihren Anzeigetext kürzen, Tabellenstriche entschärfen."""
    line = WIKILINK.sub(lambda m: m.group(2) or m.group(1).split("/")[-1], line)
    return line.replace("|", "/").strip()


def source_date(line: str) -> dt.date | None:
    hits = QUELLDATUM.findall(line)
    if not hits:
        return None
    day, month, year = hits[-1]
    return dt.date(int(year), int(month), int(day))


def newest_lines(lines: list[str], limit: int = MAX_ZEILEN) -> tuple[list[str], int]:
    """Zeilen mit jüngstem Quelldatum zuerst. Zeilen ohne Datum behalten ihren Platz am Ende."""
    order = sorted(range(len(lines)),
                   key=lambda i: (-(source_date(lines[i]) or dt.date.min).toordinal(), i))
    picked = [plain(lines[i]) for i in order[:limit]]
    return picked, max(0, len(lines) - limit)


def event_date(clause: str, anchor: dt.date) -> tuple[dt.date, bool] | None:
    """Datum eines Termins. Fehlt das Jahr, kommt es aus dem Datum der Quelle."""
    m = TERMIN_DATUM.search(clause)
    if not m:
        return None
    day, month = int(m.group(1)), MONATE.index(m.group(2)) + 1
    try:
        if m.group(3):
            return dt.date(int(m.group(3)), month, day), False
        guess = dt.date(anchor.year, month, day)
        if (anchor - guess).days > 180:
            guess = dt.date(anchor.year + 1, month, day)
        return guess, True
    except ValueError:
        return None


def earnings_hints(lines: list[str], anchor: dt.date) -> list[dict]:
    """Aufzählungszeilen des Aktuellen Stands, die einen Zahlentermin nennen."""
    hints = []
    for line in lines:
        if not line.startswith("- "):
            continue
        quelle = source_date(line) or anchor
        text = re.sub(r"\s*·?\s*(Stand\s*)?\[\[[^\]|]*\|\d{2}\.\d{2}\.\d{4}\]\]\s*$", "", line[2:])
        for clause in plain(text).split(";"):
            if not TERMIN_WORT.search(clause) or re.search(r"(?i)\bvom\b", clause):
                continue
            found = event_date(clause, quelle)
            if found:
                hints.append({"datum": found[0], "abgeleitet": found[1],
                              "text": clause.strip(), "quelle": quelle})
    return hints


def file_date(path: Path) -> str:
    m = re.match(r"\d{4}-\d{2}-\d{2}", path.name)
    return m.group(0) if m else ""


def link(path: Path, label: str, table: bool = False) -> str:
    target = path.relative_to(VAULT).with_suffix("").as_posix()
    return f"[[{target}{chr(92) if table else ''}|{label}]]"


def read(path: Path) -> tuple[dict, str]:
    return frontmatter(path.read_text(encoding="utf-8"))


def notes(folder: Path) -> list[Path]:
    return sorted(folder.glob("*.md")) if folder.is_dir() else []


def with_delta(meta: dict, key: str) -> str:
    value, delta = meta.get(key) or "", meta.get(f"{key}_abweichung") or ""
    return f"{value} ({delta})" if value and delta else value


def as_text(value) -> str:
    if isinstance(value, list):
        return ", ".join(value)
    return value or ""


def de(date: dt.date | str) -> str:
    if isinstance(date, str):
        if not date:
            return ""
        date = dt.date.fromisoformat(date)
    return date.strftime("%d.%m.%Y")


def collect() -> dict:
    tickers = sorted(d.name for d in BASE.iterdir() if d.is_dir() and not d.name[0].isdigit())
    sammel = []
    for folder in SAMMEL:
        for path in notes(BASE / folder):
            meta, body = read(path)
            title = meta.get("thema") or meta.get("betreff") or path.stem.split(" - ", 2)[-1]
            sammel.append({"ordner": folder, "pfad": path, "datum": file_date(path), "meta": meta,
                           "body": body, "titel": title,
                           "ticker": meta.get("erwaehnte_ticker") or []})
    rows = []
    newest = ""
    for ticker in tickers:
        root = BASE / ticker
        row = {"ticker": ticker, "stand": None, "hints": [], "instrument": ""}
        updates = notes(root / "1 technische Analyse" / "Updates")
        row["updates"] = updates
        stand = notes(root / "1 technische Analyse" / "Aktueller Stand")
        if stand:
            meta, body = read(stand[0])
            datum = str(meta.get("stand") or "")
            anchor = dt.date.fromisoformat(datum) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", datum) else dt.date.min
            kurs = [h for h in meta.get("pruefhinweise") or [] if h.startswith("Zuletzt genannter Kurs")]
            row["stand"] = {
                "pfad": stand[0], "datum": datum, "typ": meta.get("typ", ""),
                "kurs": kurs[0].split(":", 1)[-1].strip() if kurs else "",
                "zonen": newest_lines(section(body, "Kauf- oder Beobachtungszonen")),
                "ziele": newest_lines(section(body, "Kursziele")),
                "invalidierung": newest_lines(section(body, "Invalidationsbedingungen", "Invalidationsmarken")),
            }
            row["instrument"] = meta.get("instrument", "")
            if anchor != dt.date.min:
                row["hints"] = earnings_hints(body.splitlines(), anchor)
        for key, folder in (("earnings", "2 Earnings"), ("bewertung", "3 Bewertung"),
                            ("grafik", "4 Grafiken & Kalender")):
            row[key] = []
            for path in reversed(notes(root / folder)):
                meta, _ = read(path)
                row[key].append({"pfad": path, "datum": file_date(path), "meta": meta})
                row["instrument"] = row["instrument"] or meta.get("instrument", "")
        row["erwaehnt"] = sorted((s for s in sammel if ticker in s["ticker"]),
                                 key=lambda s: s["datum"], reverse=True)
        dates = [file_date(p) for p in updates] + [x["datum"] for k in ("earnings", "bewertung", "grafik") for x in row[k]]
        newest = max([newest] + dates)
        rows.append(row)
    newest = max([newest] + [s["datum"] for s in sammel])
    return {"rows": rows, "sammel": sammel, "neuester": newest, "ticker": set(tickers)}


def next_hint(row: dict) -> dict | None:
    return max(row["hints"], key=lambda h: (h["datum"], h["quelle"])) if row["hints"] else None


def header(typ: str, data: dict, today: str) -> list[str]:
    return ["---", f"typ: {typ}", "status: erzeugt", "analyst: The Long Investor",
            f"erzeugt_am: {today}", f"neuester_beitrag: {data['neuester']}",
            'erzeugt_von: "Trading/System/Automation/marktuebersicht.py"', "---", ""]


def build_overview(data: dict, today: str) -> str:
    rows = data["rows"]
    out = header("analysten-marktuebersicht", data, today)
    out += [
        "# Marktübersicht The Long Investor", "",
        "> Vom Skript erzeugt, nicht von Hand ändern. Alle Angaben sind wörtlich aus den Analystendateien übernommen: "
        "Einschätzungen des Analysten, keine Tatsachen und keine Anlageempfehlung. "
        "Kurse sind die zuletzt im Beitrag genannten, nicht die aktuellen.", "",
        "## Tabelle", "",
        "| Ticker | Wertpapier | Stand | Updates | Einschätzung | Kursziel Bewertung | Potenzial | Bewertung vom | Letzte Zahlen | Ergebnis | Nächste Zahlen |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        stand = row["stand"]
        bew = next((b for b in row["bewertung"] if b["meta"].get("einschätzung")), None)
        earn = row["earnings"][0] if row["earnings"] else None
        hint = next_hint(row)
        out.append("| " + " | ".join([
            row["ticker"], plain(row["instrument"]), stand["datum"] if stand else "kein Stand", str(len(row["updates"])),
            plain(as_text(bew["meta"].get("einschätzung"))) if bew else "",
            plain(as_text(bew["meta"].get("kursziel"))) if bew else "",
            plain(as_text(bew["meta"].get("potenzial"))) if bew else "",
            bew["datum"] if bew else "",
            f"{earn['datum']} {plain(as_text(earn['meta'].get('quartal')))}".strip() if earn else "",
            plain(as_text(earn["meta"].get("ergebnis"))) if earn else "",
            hint["datum"].isoformat() if hint else "",
        ]) + " |")

    out += ["", "## Marktweite Beiträge", ""]
    for folder in SAMMEL:
        posts = sorted((s for s in data["sammel"] if s["ordner"] == folder), key=lambda s: s["datum"], reverse=True)
        out.append(f"### {folder}")
        out.append("")
        for s in posts[:6]:
            names = f" · erwähnt: {', '.join(s['ticker'])}" if s["ticker"] else ""
            out.append(f"- {s['datum']} · {link(s['pfad'], plain(s['titel']))}{names}")
        if len(posts) > 6:
            out.append(f"- {len(posts) - 6} ältere im Ordner")
        if not posts:
            out.append("- keine")
        out.append("")

    out += ["## Wertpapiere", ""]
    for row in rows:
        stand = row["stand"]
        out.append(f"### {row['ticker']}")
        out.append("")
        if row["instrument"]:
            out.append(f"- **Wertpapier:** {plain(row['instrument'])}")
        if stand:
            alt = "" if stand["typ"] == "analysten-aktueller-stand" else f" · altes Format ({stand['typ']})"
            out.append(f"- **Aktueller Stand:** {link(stand['pfad'], stand['datum'] or 'ohne Datum')} · "
                       f"{len(row['updates'])} Update(s){alt}")
            if stand["kurs"]:
                out.append(f"- **Kurs laut Analyst:** {plain(stand['kurs'])}")
            for label, key in (("Kauf- oder Beobachtungszonen", "zonen"), ("Kursziele", "ziele"),
                               ("Invalidierung", "invalidierung")):
                lines, rest = stand[key]
                if not lines:
                    continue
                out.append(f"- **{label}:**")
                for line in lines:
                    out.append(f"    - {line.lstrip('- ').strip()}")
                if rest:
                    out.append(f"    - {rest} weitere im Aktuellen Stand")
        else:
            out.append("- **Aktueller Stand:** keiner")
        for b in row["bewertung"][:2]:
            m = b["meta"]
            parts = [as_text(m.get("einschätzung")), f"Kurs {m['kurs']}" if m.get("kurs") else "",
                     f"Kursziel {m['kursziel']}" if m.get("kursziel") else "", as_text(m.get("potenzial")),
                     f"PDF {m['pdf']}" if m.get("pdf") else ""]
            art = "Equity Brief" if "Equity Brief" in b["pfad"].name else "Bewertung"
            out.append(" · ".join([f"- **{art}:** {link(b['pfad'], b['datum'])}"] + [plain(p) for p in parts if p]))
        if row["earnings"]:
            e = row["earnings"][0]
            m = e["meta"]
            parts = [as_text(m.get("quartal")), as_text(m.get("ergebnis")),
                     f"Umsatz {with_delta(m, 'umsatz')}" if m.get("umsatz") else "",
                     f"EPS {with_delta(m, 'eps')}" if m.get("eps") else "",
                     f"Guidance {as_text(m.get('guidance'))}" if m.get("guidance") else ""]
            out.append(" · ".join([f"- **Letzte Zahlen:** {link(e['pfad'], e['datum'])}"] + [plain(p) for p in parts if p]))
        if row["grafik"]:
            out.append(f"- **Grafik:** {link(row['grafik'][0]['pfad'], row['grafik'][0]['datum'])}")
        hint = next_hint(row)
        if hint:
            jahr = ", Jahr abgeleitet" if hint["abgeleitet"] else ""
            out.append(f"- **Nächste Zahlen:** {hint['datum'].isoformat()} · „{hint['text']}“ "
                       f"(Update {de(hint['quelle'])}{jahr})")
        if row["erwaehnt"]:
            out.append("- **Erwähnt in:** " + ", ".join(
                link(s["pfad"], f"{s['datum']} {plain(s['titel'])}") for s in row["erwaehnt"][:3]))
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def calendar_posts(data: dict) -> list[dict]:
    posts = []
    for s in data["sammel"]:
        if s["meta"].get("typ") != "analysten-earnings-kalender" and "earnings calendar" not in s["titel"].lower():
            continue
        termine = []
        for line in section(s["body"], "Termine"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            m = re.fullmatch(r"(\d{2})\.(\d{2})\.(\d{4})", cells[1]) if len(cells) >= 4 else None
            if not m:
                continue
            day = dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
            for when, cell in (("vor Eröffnung", cells[2]), ("nach Schluss", cells[3])):
                cell = cell.replace("(aus Grafik)", "").strip()
                if cell and not cell.lower().startswith("keine"):
                    termine.append({"datum": day, "wann": when, "werte": cell})
        posts.append({"post": s, "termine": termine})
    return posts


def build_calendar(data: dict, today: str) -> str:
    by_ticker = {r["ticker"]: r for r in data["rows"]}
    out = header("analysten-kalender", data, today)
    out += [
        "# Kalender The Long Investor", "",
        "> Vom Skript erzeugt, nicht von Hand ändern. Die Termine stehen so in den Beiträgen des Analysten. "
        "Sie sind nach Datum sortiert, vergangene stehen mit drin. Ein Termin mit „um den“ ist eine Erwartung, kein fester Tag.", "",
        "## Termine", "",
        "| Datum | Wert | Termin | Quelle |", "|---|---|---|---|",
    ]
    entries = []
    for row in data["rows"]:
        for h in row["hints"]:
            jahr = ", Jahr abgeleitet" if h["abgeleitet"] else ""
            entries.append((h["datum"], row["ticker"],
                            link(row["stand"]["pfad"], row["ticker"], table=True), h["text"],
                            f"Aktueller Stand, Update {de(h['quelle'])}{jahr}"))
    posts = calendar_posts(data)
    for p in posts:
        for t in p["termine"]:
            werte = t["werte"]
            for ticker in sorted(data["ticker"]):
                if re.search(rf"\b{re.escape(ticker)}\b", werte) and by_ticker[ticker]["stand"]:
                    werte = re.sub(rf"\b{re.escape(ticker)}\b",
                                   link(by_ticker[ticker]["stand"]["pfad"], ticker, table=True), werte, count=1)
            entries.append((t["datum"], "", werte, f"Quartalszahlen {t['wann']}",
                            link(p["post"]["pfad"], f"Earnings-Kalender {p['post']['datum']}", table=True)))
    seen = set()
    for datum, ticker, wert, text, quelle in sorted(entries, key=lambda e: (e[0], e[1], e[3])):
        key = (datum, ticker or wert)
        if key in seen:
            continue
        seen.add(key)
        out.append(f"| {datum.isoformat()} | {wert} | {text} | {quelle} |")
    if not entries:
        out.append("| | | keine | |")

    out += ["", "## Gemeldete Zahlen", "",
            "| Datum | Ticker | Quartal | Ergebnis | Umsatz | EPS | Guidance | Datei |",
            "|---|---|---|---|---|---|---|---|"]
    reported = sorted(((e, r["ticker"]) for r in data["rows"] for e in r["earnings"]),
                      key=lambda x: (x[0]["datum"], x[1]), reverse=True)
    for e, ticker in reported:
        m = e["meta"]
        out.append("| " + " | ".join([
            e["datum"], ticker, plain(as_text(m.get("quartal"))), plain(as_text(m.get("ergebnis"))),
            plain(with_delta(m, "umsatz")), plain(with_delta(m, "eps")), plain(as_text(m.get("guidance"))),
            link(e["pfad"], "Earnings", table=True)]) + " |")

    out += ["", "## Kalender-Beiträge des Analysten", ""]
    for p in sorted(posts, key=lambda p: p["post"]["datum"], reverse=True):
        m = p["post"]["meta"]
        span = f" · Woche {m['zeitraum_von']} bis {m['zeitraum_bis']}" if m.get("zeitraum_von") else ""
        state = f"{len(p['termine'])} Termin(e) ausgelesen" if p["termine"] else "Termine nicht ausgelesen, nur Grafik"
        out.append(f"- {p['post']['datum']} · {link(p['post']['pfad'], plain(p['post']['titel']))}{span} · {state}")
    if not posts:
        out.append("- keine")
    return "\n".join(out).rstrip() + "\n"


def write_if_changed(path: Path, text: str) -> bool:
    def core(s: str) -> str:
        return re.sub(r"^erzeugt_am: .*$", "", s, count=1, flags=re.M)
    if path.exists() and core(path.read_text(encoding="utf-8")) == core(text):
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


def self_test() -> None:
    meta, body = frontmatter(
        '---\ntyp: x\nkurs: "68 USD"\nergebnis:\n- beat\nerwaehnte_ticker: [AMD, "NVDA"]\n'
        'konzepte:\n  - "[[A/B|B]]"\nverarbeitung:\n  modell: "m"\nleer:\n---\n\n## Kursziele\n- a\n\n## Ende\n')
    assert meta["kurs"] == "68 USD" and meta["ergebnis"] == ["beat"], meta
    assert meta["erwaehnte_ticker"] == ["AMD", "NVDA"] and meta["konzepte"] == ["[[A/B|B]]"], meta
    assert meta["leer"] == "" and meta["verarbeitung"] == "" and "modell" not in meta, meta
    assert section(body, "Fehlt", "Kursziele") == ["- a"]
    assert plain("**5 USD** – [[T/N/Welle 3|Welle 3]] und [[X/Y]] | z") == "**5 USD** – Welle 3 und Y / z"

    anchor = dt.date(2026, 12, 13)
    lines = ["- Nächste Zahlen erwartet um den 2. Februar 2027 [[2026-12-06 - AMD - Analysten-Update|06.12.2026]]",
             "- Streit um Frequenzen; nächster Quartalsbericht am 1. März 2027 · Stand [[u|10.12.2026]]",
             "- Quartalszahlen vom 29. Oktober: Umsatz 11,0 Mrd. USD [[u|16.11.2026]]",
             "- Nächste Earnings am 2. Januar vor Nachkäufen",
             "Fließtext mit den Zahlen am 2. Februar 2027 zählt nicht.",
             "- Nachkäufe erst nach den Zahlen am Donnerstag"]
    hints = earnings_hints(lines, anchor)
    assert [(h["datum"].isoformat(), h["abgeleitet"]) for h in hints] == [
        ("2027-02-02", False), ("2027-03-01", False), ("2027-01-02", True)], hints
    assert hints[0]["quelle"] == dt.date(2026, 12, 6) and hints[0]["text"].endswith("2027"), hints[0]
    assert hints[1]["text"] == "nächster Quartalsbericht am 1. März 2027", hints[1]
    assert event_date("Zahlen am 24. November", dt.date(2026, 11, 3)) == (dt.date(2026, 11, 24), True)
    assert event_date("Zahlen am 31. Februar 2027", anchor) is None

    picked, rest = newest_lines(["- alt [[u|01.11.2026]]", "- ohne Datum", "- neu [[u|13.12.2026]]"], limit=2)
    assert picked == ["- neu 13.12.2026", "- alt 01.11.2026"] and rest == 1, picked
    print("self-test ok")


def main() -> None:
    if sys.argv[1:] == ["self-test"]:
        self_test()
        return
    data = collect()
    today = dt.date.today().isoformat()
    for name, text in (("Marktübersicht.md", build_overview(data, today)),
                       ("Kalender.md", build_calendar(data, today))):
        changed = write_if_changed(OUT_DIR / name, text)
        print(f"{name}: {'geschrieben' if changed else 'unverändert'}")
    with_stand = sum(1 for r in data["rows"] if r["stand"])
    print(f"{len(data['rows'])} Ticker, {with_stand} mit Aktuellem Stand, neuester Beitrag {data['neuester']}")


if __name__ == "__main__":
    main()
