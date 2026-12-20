#!/usr/bin/env python3
"""Hilfsskript für die Agenten, die Begriffsnotizen pflegen.

Der Zuordnungs-Agent schreibt nur Quellenzeilen (link).
Der Ergänzungs-Agent hängt nur neue Stichpunkte an (add).
Der Dubletten-Agent führt Stichpunkte mit derselben Aussage zusammen (dedup).
Der Agent für leere Begriffe sucht Fragmente und trägt nach (nachtrag).
Keine Rolle schreibt eine Begriffsnotiz im Ganzen neu.

Aufrufe:
  python3 apply_update.py prepare
  python3 apply_update.py next
  python3 apply_update.py link zuordnungen.json
  python3 apply_update.py add ergaenzungen.json
  python3 apply_update.py pending
  python3 apply_update.py link-shards
  python3 apply_update.py fill-shards
  python3 apply_update.py bestand
  python3 apply_update.py dedup-shards [Themennummer]
  python3 apply_update.py dedup dedup-01.json
  python3 apply_update.py such-shards
  python3 apply_update.py kandidaten such-01.json
  python3 apply_update.py fund-shards
  python3 apply_update.py nachtrag fund-01.json
  python3 apply_update.py publish "Commit-Nachricht"
  python3 apply_update.py self-test

Modell und Grenzen liegen in parameter.json neben diesem Skript.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

SECTIONS = (
    "Kurzdefinition",
    "Kernaussagen",
    "Funktionsweise",
    "Voraussetzungen",
    "Anwendung im Trading",
    "Regeln und Kriterien",
    "Risiken und Grenzen",
    "Beispiele",
    "Unterschiedliche Quellenpositionen",
    "Quellen und Fundstellen",
    "Verwandte Themen",
)
FORBIDDEN_SECTIONS = frozenset({"Eigene Erkenntnisse"})
CONTENT_SECTIONS = tuple(
    title for title in SECTIONS if title not in {"Quellen und Fundstellen", "Verwandte Themen"}
)
NO_SOURCE_PREFIX = "> Keine Quelle:"
PRIORITY_ORDER = {"A": 0, "B": 1, "C": 2}
LOCKED_STATUS = frozenset({"geprüft", "archiviert"})
MAX_BULLET_CHARS = 2000
PAGE_DASH = "–"
BULLET_CHARS = 220
CURSOR_MODELS = frozenset(
    {
        "grok-4.7-low",
        "grok-4.7-medium",
        "grok-4.7-high",
        "grok-4.7-xhigh",
    }
)
CLAUDE_MODELS = frozenset({"sonnet", "opus"})
PROFILES = {
    "cursor": ("jakob/features", "grok-4.7-medium", "grok-4.7-high", CURSOR_MODELS),
    "claude": ("alex/features", "sonnet", "opus", CLAUDE_MODELS),
}
STRENGE_TEXT = {
    "streng": (
        "Nur zuordnen, wenn das Fragment den Begriff definiert, eine Regel gibt oder ein Kriterium nennt. "
        "Eine Erwähnung, ein Beispiel oder ein Wort im Inhaltsverzeichnis reicht nicht. Lieber zu wenige als zu viele."
    ),
    "mittel": (
        "Nur zuordnen, wenn das Fragment den Begriff erklärt oder eine konkrete Regel daran hängt. "
        "Eine bloße Namensnennung reicht nicht."
    ),
    "locker": (
        "Zuordnen, wenn der Begriff im Fragment eine Rolle spielt. "
        "Ein Inhaltsverzeichnis oder eine Namensliste ohne Ausführung reicht nicht."
    ),
}
NOTES_PREFIX = "01_Dateiarchitektur_Finanzen/Trading/Notes/"
LEDGER_REL = "01_Dateiarchitektur_Finanzen/Trading/Pilot/data/ledger.jsonl"
APPLY_REL = "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py"
PARAMETER_REL = "01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/parameter.json"
EMPTY_REL = "01_Dateiarchitektur_Finanzen/Trading/Pilot/data/leere-notizen.json"
MATCHING_REL = "01_Dateiarchitektur_Finanzen/Trading/Pilot/data/matching-liste.md"


@dataclass(frozen=True)
class Roots:
    vault: Path
    trading: Path
    notes: Path
    blocks: Path
    register: Path
    ledger: Path


def default_roots() -> Roots:
    trading = Path(__file__).resolve().parents[2]
    return Roots(
        vault=trading.parent,
        trading=trading,
        notes=trading / "Notes",
        blocks=trading / "Pilot" / "blocks",
        register=trading / "System" / "Automation" / "concept-links.json",
        ledger=trading / "Pilot" / "data" / "ledger.jsonl",
    )


@dataclass(frozen=True)
class Lauf:
    app: str = ""
    branch: str = ""
    zuordnung_modell: str = ""
    strenge: str = "locker"
    max_begriffe: int = 25
    link_shard_size: int = 4
    ergaenzung_modell: str = ""
    max_neue_punkte: int = 20
    max_zeichen: int = 1500
    wiederholung_schwelle: float = 0.72
    fill_shard_size: int = 3
    vorhandene_punkte: int = 12
    dedup_modell: str = ""
    dedup_zeichen: int = 40000
    welle: int = 12
    dedup_neue_woerter: float = 0.35
    leere_pro_lauf: int = 40
    such_shard_size: int = 10
    max_fragmente: int = 5
    seitenversatz: int = 2


def detect_runtime(env: dict | None = None, branch: str = "") -> str:
    source = os.environ if env is None else env
    forced = str(source.get("FINVAULT_APP") or "").strip().lower()
    if forced in PROFILES:
        return forced
    if str(source.get("CLAUDECODE") or "") == "1" or source.get("CLAUDE_CODE_ENTRYPOINT"):
        return "claude"
    if source.get("CURSOR_AGENT"):
        return "cursor"
    if branch == "alex/features":
        return "claude"
    if branch == "jakob/features":
        return "cursor"
    return ""


def clamp_modell(value: object, default: str, allowed: frozenset[str]) -> str:
    if value is None or value == "":
        return default
    text = str(value).strip()
    if text in allowed:
        return text
    print(f"parameter modell {text} ungültig, {default}", file=sys.stderr)
    return default


def clamp_strenge(value: object) -> str:
    if value is None or value == "":
        return "mittel"
    text = str(value).strip().lower()
    if text in STRENGE_TEXT:
        return text
    print(f"parameter strenge {text} ungültig, mittel", file=sys.stderr)
    return "mittel"


def clamp_int(value: object, default: int, low: int, high: int, label: str) -> int:
    if value is None or value == "":
        return default
    try:
        number = int(value)
    except (TypeError, ValueError):
        print(f"parameter {label} ungültig, {default}", file=sys.stderr)
        return default
    if number < low or number > high:
        bounded = min(max(number, low), high)
        print(f"parameter {label} auf {bounded} begrenzt", file=sys.stderr)
        return bounded
    return number


def clamp_schwelle(
    value: object,
    default: float,
    label: str = "wiederholung_schwelle",
    high: float = 0.95,
) -> float:
    if value is None or value == "":
        return default
    try:
        number = float(value)
    except (TypeError, ValueError):
        print(f"parameter {label} ungültig, {default}", file=sys.stderr)
        return default
    if number < 0 or number > high:
        bounded = min(max(number, 0.0), high)
        print(f"parameter {label} auf {bounded} begrenzt", file=sys.stderr)
        return bounded
    return number


def load_lauf(env: dict | None = None, branch: str = "") -> Lauf:
    defaults = Lauf()
    app = detect_runtime(env, branch)
    profile = PROFILES.get(app)
    if profile is None:
        print(
            "anwendung unerkannt. Cursor setzt CURSOR_AGENT, Claude setzt CLAUDECODE. "
            "Sonst FINVAULT_APP=cursor oder FINVAULT_APP=claude.",
            file=sys.stderr,
        )
        return defaults
    branch_name, zuordnung_default, ergaenzung_default, allowed = profile
    path = Path(__file__).resolve().parent / "parameter.json"
    if not path.is_file():
        print("parameter fehlt, Voreinstellung", file=sys.stderr)
        return Lauf(
            app=app,
            branch=branch_name,
            zuordnung_modell=zuordnung_default,
            ergaenzung_modell=ergaenzung_default,
            dedup_modell=ergaenzung_default,
        )
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"parameter ungültig: {exc}", file=sys.stderr)
        return defaults
    if not isinstance(data, dict):
        print("parameter ungültig, Voreinstellung", file=sys.stderr)
        return defaults
    grenzen = data.get("grenzen") or {}
    chosen = data.get(app) or {}
    if not isinstance(grenzen, dict) or not isinstance(chosen, dict):
        print("parameter abschnitte ungültig, Voreinstellung", file=sys.stderr)
        return defaults
    configured_branch = str(chosen.get("branch") or "").strip() or branch_name
    return Lauf(
        app=app,
        branch=configured_branch,
        zuordnung_modell=clamp_modell(chosen.get("zuordnung_modell"), zuordnung_default, allowed),
        strenge=clamp_strenge(grenzen.get("strenge")),
        max_begriffe=clamp_int(
            grenzen.get("max_begriffe_pro_fragment"),
            defaults.max_begriffe,
            1,
            40,
            "max_begriffe_pro_fragment",
        ),
        link_shard_size=clamp_int(
            grenzen.get("fragmente_pro_shard_zuordnung"),
            defaults.link_shard_size,
            1,
            8,
            "fragmente_pro_shard_zuordnung",
        ),
        ergaenzung_modell=clamp_modell(
            chosen.get("ergaenzung_modell"),
            ergaenzung_default,
            allowed,
        ),
        max_neue_punkte=clamp_int(
            grenzen.get("max_neue_punkte_pro_fragment"),
            defaults.max_neue_punkte,
            1,
            30,
            "max_neue_punkte_pro_fragment",
        ),
        max_zeichen=clamp_int(
            grenzen.get("max_zeichen_pro_punkt"),
            defaults.max_zeichen,
            80,
            MAX_BULLET_CHARS,
            "max_zeichen_pro_punkt",
        ),
        wiederholung_schwelle=clamp_schwelle(
            grenzen.get("wiederholung_schwelle"),
            defaults.wiederholung_schwelle,
        ),
        fill_shard_size=clamp_int(
            grenzen.get("fragmente_pro_shard_ergaenzung"),
            defaults.fill_shard_size,
            1,
            8,
            "fragmente_pro_shard_ergaenzung",
        ),
        vorhandene_punkte=clamp_int(
            grenzen.get("vorhandene_punkte_zeigen"),
            defaults.vorhandene_punkte,
            0,
            40,
            "vorhandene_punkte_zeigen",
        ),
        dedup_modell=clamp_modell(chosen.get("dedup_modell"), ergaenzung_default, allowed),
        dedup_zeichen=clamp_int(
            grenzen.get("dedup_zeichen_pro_shard"),
            defaults.dedup_zeichen,
            5000,
            120000,
            "dedup_zeichen_pro_shard",
        ),
        welle=clamp_int(grenzen.get("shards_pro_welle"), defaults.welle, 1, 40, "shards_pro_welle"),
        dedup_neue_woerter=clamp_schwelle(
            grenzen.get("dedup_max_neue_woerter"),
            defaults.dedup_neue_woerter,
            "dedup_max_neue_woerter",
            1.0,
        ),
        leere_pro_lauf=clamp_int(
            grenzen.get("leere_begriffe_pro_lauf"),
            defaults.leere_pro_lauf,
            1,
            200,
            "leere_begriffe_pro_lauf",
        ),
        such_shard_size=clamp_int(
            grenzen.get("begriffe_pro_shard_suche"),
            defaults.such_shard_size,
            1,
            30,
            "begriffe_pro_shard_suche",
        ),
        max_fragmente=clamp_int(
            grenzen.get("max_fragmente_pro_leerem_begriff"),
            defaults.max_fragmente,
            1,
            20,
            "max_fragmente_pro_leerem_begriff",
        ),
        seitenversatz=clamp_int(grenzen.get("seitenversatz"), defaults.seitenversatz, 0, 60, "seitenversatz"),
    )


def require_lauf() -> Lauf:
    lauf = load_lauf()
    if not lauf.app or not lauf.branch:
        raise RuntimeError(
            "Anwendung unerkannt. Cursor setzt CURSOR_AGENT, Claude setzt CLAUDECODE. "
            "Sonst FINVAULT_APP=cursor oder FINVAULT_APP=claude."
        )
    return lauf


def limit_names(names: list, cap: int) -> tuple[list[str], int]:
    kept: list[str] = []
    seen: set[str] = set()
    extra = 0
    for name in names:
        begriff = str(name).strip()
        if not begriff or begriff in seen:
            continue
        seen.add(begriff)
        if len(kept) >= cap:
            extra += 1
            continue
        kept.append(begriff)
    return kept, extra


def today() -> str:
    return datetime.now(ZoneInfo("Europe/Berlin")).date().isoformat()


def load_records(path: Path) -> list[dict]:
    raw = path.read_text(encoding="utf-8").strip()
    if not raw:
        return []
    if raw.startswith("["):
        data = json.loads(raw)
        if not isinstance(data, list):
            raise ValueError(f"{path}: Liste erwartet")
        return data
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        data = None
    if isinstance(data, dict):
        return [data]
    records = []
    for line in raw.splitlines():
        line = line.strip()
        if line:
            records.append(json.loads(line))
    return records


def load_register(path: Path) -> dict[str, dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    found: dict[str, dict] = {}
    for row in data.get("konzepte", []):
        if row.get("zieltyp") != "wissensnotiz":
            continue
        name = str(row.get("begriff") or "").strip()
        if not name:
            continue
        current = found.get(name)
        if current is None or (row.get("primaer") and not current.get("primaer")):
            found[name] = row
    return found


def vault_rel(roots: Roots, path: Path) -> str:
    return path.resolve().relative_to(roots.vault.resolve()).as_posix()


def resolve_fragment(roots: Roots, raw: str) -> Path:
    given = Path(raw)
    candidates = []
    if given.is_absolute():
        candidates.append(given)
    else:
        candidates.extend(
            [
                Path.cwd() / given,
                roots.vault / given,
                roots.trading / given,
                roots.blocks / given,
            ]
        )
    blocks = roots.blocks.resolve()
    for candidate in candidates:
        if not candidate.is_file():
            continue
        resolved = candidate.resolve()
        if blocks in resolved.parents or resolved.parent == blocks:
            return resolved
        try:
            resolved.relative_to(blocks)
        except ValueError:
            continue
        return resolved
    raise FileNotFoundError(raw)


def note_path(roots: Roots, row: dict) -> Path:
    target = roots.vault / str(row["zielpfad"])
    resolved = target.resolve()
    resolved.relative_to(roots.notes.resolve())
    if not resolved.is_file():
        raise FileNotFoundError(row["zielpfad"])
    return resolved


def split_document(text: str) -> tuple[list[str], list[str]]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("Frontmatter fehlt")
    end = None
    for index in range(1, min(len(lines), 40)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        raise ValueError("Frontmatter nicht geschlossen")
    return lines[: end + 1], lines[end + 1 :]


def field_value(lines: list[str], key: str) -> str:
    prefix = f"{key}:"
    for line in lines:
        if line.startswith(prefix):
            return line.split(":", 1)[1].strip()
    return ""


def set_field(lines: list[str], key: str, value: str) -> None:
    prefix = f"{key}:"
    for index, line in enumerate(lines):
        if line.startswith(prefix):
            lines[index] = f"{key}: {value}"
            return
    raise ValueError(f"Feld {key} fehlt")


def write_document(path: Path, front: list[str], body: list[str]) -> None:
    text = "\n".join(front + body).rstrip() + "\n"
    path.write_text(text, encoding="utf-8")


def book_and_pages(fragment: Path) -> tuple[str, str]:
    heading = ""
    for line in fragment.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            heading = line[2:].strip()
            break
    book = heading.split(" — ")[0].strip() if heading else fragment.parent.name
    match = None
    # The span is the trailing -pNNN-pNNN.md. The first "-p" in the name can
    # belong to the book slug, as in markets-in-profile.
    found = re.search(r"-p(\d+)-p(\d+)\.md$", fragment.name)
    if found:
        start, end = int(found.group(1)), int(found.group(2))
        match = f"S. {start}" if start == end else f"S. {start}{PAGE_DASH}{end}"
    if match is None:
        match = "S. ?"
    return book, match


def source_line(roots: Roots, fragment: Path) -> str:
    book, pages = book_and_pages(fragment)
    link = vault_rel(roots, fragment).removesuffix(".md")
    return f"- {book}, {pages} → [[{link}|{pages}]]"


def section_bounds(lines: list[str], title: str) -> tuple[int, int] | None:
    start = None
    for index, line in enumerate(lines):
        if line.strip() == f"## {title}":
            start = index
            break
    if start is None:
        return None
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("## "):
            end = index
            break
    return start, end


def bullet_text(line: str) -> str:
    text = " ".join(line.strip().split())
    if text.startswith("- "):
        text = text[2:]
    return text


def normalize_bullet(text: str) -> str:
    return bullet_text(text)


STOPWORDS = frozenset(
    """
    aber alle allem allen aller alles als also auch auf aus bei bin bis bist da
    damit dann das dass der den des dem die dies diese diesem diesen dieser
    dieses doch dort du durch ein eine einem einen einer eines er es euer für
    hatte hatten hier hin ich ihm ihn ihnen ihr ihre ihrem ihren ihres im in ist
    jede jedem jeden jeder jedes jetzt kann kein keine keinem keinen keiner
    keines können man mit muss müssen nach nicht nichts noch nur ob oder ohne
    sehr sein seine seinem seinen seiner seines selbst sich sie sind so solche
    sondern sonst über um und uns unser unsere unserem unseren unserer unseres
    unter vom von vor während war waren was weg weil weiter welche welchem
    welchen welcher welches wenn wer werde werden wie wir wird wirst wo wollen
    wollte wurde wurden würde würden zu zum zur zwar the and with that this from
    into over when your their they are was were been have has had not but for
    you its his her
    """.split()
)


def content_tokens(text: str) -> set[str]:
    return {
        word
        for word in re.findall(r"[a-z0-9äöüß]+", text.lower())
        if len(word) > 3 and word not in STOPWORDS
    }


def too_similar(candidate: str, existing: str, threshold: float) -> bool:
    if threshold <= 0:
        return False
    left = content_tokens(candidate)
    right = content_tokens(existing)
    if len(left) < 4 or len(right) < 4:
        return False
    union = left | right
    if not union:
        return False
    return len(left & right) / len(union) >= threshold


def append_bullets(
    body: list[str],
    title: str,
    bullets: list[str],
    *,
    similar: float = 0.0,
) -> tuple[list[str], int]:
    bounds = section_bounds(body, title)
    if bounds is None:
        raise ValueError(f"Abschnitt fehlt: {title}")
    start, end = bounds
    content = body[start + 1 : end]
    while content and content[-1].strip() == "":
        content.pop()
    existing = {bullet_text(line) for line in content if line.strip().startswith("- ")}
    added = 0
    for bullet in bullets:
        cleaned = normalize_bullet(bullet)
        if not cleaned:
            continue
        if len(cleaned) > MAX_BULLET_CHARS:
            raise ValueError(f"Stichpunkt zu lang ({len(cleaned)} Zeichen) in {title}")
        if cleaned in existing or any(too_similar(cleaned, item, similar) for item in existing):
            if cleaned not in existing:
                print(f"wiederholt {title}: {cleaned[:60]}")
            continue
        content.append(f"- {cleaned}")
        existing.add(cleaned)
        added += 1
    if added == 0:
        return body, 0
    trailing = [""] if end < len(body) else []
    if content and content[0].strip() != "":
        content = ["", *content]
    rebuilt = body[: start + 1] + content + trailing + body[end:]
    return rebuilt, added


def apply_correction(body: list[str], title: str, old: str, new: str) -> tuple[list[str], int]:
    bounds = section_bounds(body, title)
    if bounds is None:
        raise ValueError(f"Abschnitt fehlt: {title}")
    start, end = bounds
    wanted = normalize_bullet(old)
    replacement = normalize_bullet(new)
    if not wanted or not replacement:
        raise ValueError("Korrektur braucht alt und neu")
    if len(replacement) > MAX_BULLET_CHARS:
        raise ValueError(f"Korrektur zu lang in {title}")
    hits = [
        index
        for index in range(start + 1, end)
        if body[index].strip().startswith("- ") and bullet_text(body[index]) == wanted
    ]
    if len(hits) != 1:
        return body, 0
    body = list(body)
    body[hits[0]] = f"- {replacement}"
    return body, 1


def drop_placeholder(body: list[str]) -> list[str]:
    skip = {
        "> [!info] Platzhalter",
        "> Diese Notiz ist angelegt, aber noch nicht befüllt. Inhalte werden ausschließlich aus geprüften Quellen ergänzt (siehe `quellen`).",
    }
    return [
        line
        for line in body
        if line.strip() not in skip and not line.strip().startswith(NO_SOURCE_PREFIX)
    ]


def append_ledger(roots: Roots, record: dict) -> None:
    roots.ledger.parent.mkdir(parents=True, exist_ok=True)
    with roots.ledger.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def load_assigned(roots: Roots) -> set[str]:
    if not roots.ledger.is_file():
        return set()
    assigned: set[str] = set()
    for line in roots.ledger.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("op") != "zugeordnet":
            continue
        fragment = str(row.get("fragment") or "").replace("\\", "/")
        if fragment:
            assigned.add(fragment)
    return assigned


def open_books(roots: Roots) -> list[tuple[Path, list[Path]]]:
    if not roots.blocks.is_dir():
        return []
    assigned = load_assigned(roots)
    found: list[tuple[Path, list[Path]]] = []
    for folder in sorted(path for path in roots.blocks.iterdir() if path.is_dir()):
        pending_files = [
            fragment
            for fragment in sorted(folder.glob("*.md"))
            if vault_rel(roots, fragment) not in assigned
        ]
        if pending_files:
            found.append((folder, pending_files))
    return found


def load_applied(roots: Roots) -> set[tuple[str, str]]:
    if not roots.ledger.is_file():
        return set()
    applied: set[tuple[str, str]] = set()
    for line in roots.ledger.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("op") != "add":
            continue
        begriff = str(row.get("begriff") or "")
        fragment = str(row.get("fragment") or "")
        if begriff and fragment:
            applied.add((begriff, fragment))
    return applied


def note_index(register: dict[str, dict]) -> dict[str, str]:
    index: dict[str, str] = {}
    for name, row in register.items():
        index[str(row["zielpfad"]).replace("\\", "/")] = name
    return index


def fragment_from_link(target: str) -> str:
    target = target.strip()
    if target.endswith(".md"):
        return target
    return f"{target}.md"


def link_records(body: list[str]) -> list[str]:
    found = []
    for line in body:
        marker = "[["
        if marker not in line or line.strip().startswith(">"):
            continue
        start = line.find(marker)
        end = line.find("|", start)
        close = line.find("]]", start)
        if end == -1 or close == -1 or end > close:
            continue
        target = line[start + 2 : end].strip()
        if "/Pilot/blocks/" in target:
            found.append(fragment_from_link(target))
    return found


def cmd_link(roots: Roots, records: list[dict], *, dry_run: bool) -> int:
    register = load_register(roots.register)
    assigned = load_assigned(roots)
    lauf = load_lauf()
    errors = 0
    for record in records:
        raw_fragment = str(record.get("fragment") or "").strip()
        if "begriffe" not in record:
            print("fehler: fragment und begriffe fehlen", file=sys.stderr)
            errors += 1
            continue
        names = record.get("begriffe")
        if isinstance(names, str):
            names = [names]
        if not raw_fragment or not isinstance(names, list):
            print("fehler: fragment und begriffe fehlen", file=sys.stderr)
            errors += 1
            continue
        try:
            fragment = resolve_fragment(roots, raw_fragment)
        except (FileNotFoundError, ValueError) as exc:
            print(f"fehler: Fragment nicht lesbar: {exc}", file=sys.stderr)
            errors += 1
            continue
        line = source_line(roots, fragment)
        fragment_rel = vault_rel(roots, fragment)
        if fragment_rel in assigned:
            print(f"erledigt {fragment.name}")
            continue
        names, extra = limit_names(names, lauf.max_begriffe)
        if extra:
            print(f"gekürzt {fragment.name} {len(names)}/{len(names) + extra}")
        fragment_errors = 0
        linked: list[str] = []
        for name in names:
            begriff = str(name).strip()
            row = register.get(begriff)
            if row is None:
                print(f"unbekannt {begriff}")
                fragment_errors += 1
                errors += 1
                continue
            try:
                path = note_path(roots, row)
                text = path.read_text(encoding="utf-8")
                front, body = split_document(text)
            except (OSError, ValueError) as exc:
                print(f"fehler: {begriff}: {exc}", file=sys.stderr)
                fragment_errors += 1
                errors += 1
                continue
            status = field_value(front, "status")
            if status in LOCKED_STATUS:
                print(f"gesperrt {begriff} status={status}")
                fragment_errors += 1
                errors += 1
                continue
            if line in text:
                print(f"vorhanden {begriff}")
                linked.append(begriff)
                continue
            try:
                body, added = append_bullets(body, "Quellen und Fundstellen", [line[2:]])
            except ValueError as exc:
                print(f"fehler: {begriff}: {exc}", file=sys.stderr)
                fragment_errors += 1
                errors += 1
                continue
            if added == 0:
                print(f"vorhanden {begriff}")
                linked.append(begriff)
                continue
            print(f"verlinkt {begriff} <- {fragment.name}")
            linked.append(begriff)
            if dry_run:
                continue
            write_document(path, front, body)
            append_ledger(
                roots,
                {
                    "ts": today(),
                    "op": "link",
                    "begriff": begriff,
                    "fragment": fragment_rel,
                    "note": vault_rel(roots, path),
                    "line": line,
                },
            )
        if fragment_errors:
            continue
        print(f"zugeordnet {fragment.name}")
        if dry_run:
            continue
        append_ledger(
            roots,
            {
                "ts": today(),
                "op": "zugeordnet",
                "fragment": fragment_rel,
                "begriffe": linked,
            },
        )
        assigned.add(fragment_rel)
    return 1 if errors else 0


def cap_sections(begriff: str, sections: dict, lauf: Lauf) -> dict:
    remaining = lauf.max_neue_punkte
    kept: dict = {}
    dropped = 0
    long_ones = 0
    for title, bullets in sections.items():
        if isinstance(bullets, str):
            bullets = [bullets]
        if not isinstance(bullets, list):
            raise TypeError(f"Abschnitt {title} ist keine Liste")
        chosen: list[str] = []
        for bullet in bullets:
            cleaned = normalize_bullet(str(bullet))
            if not cleaned:
                continue
            if len(cleaned) > lauf.max_zeichen:
                long_ones += 1
                continue
            if remaining <= 0:
                dropped += 1
                continue
            chosen.append(cleaned)
            remaining -= 1
        if chosen:
            kept[str(title)] = chosen
    if long_ones:
        print(f"zu-lang {begriff} {long_ones}")
    if dropped:
        print(f"punkte-gekürzt {begriff} {dropped}")
    return kept


def cmd_add(
    roots: Roots,
    records: list[dict],
    *,
    dry_run: bool,
    with_source: bool = False,
    lauf: Lauf | None = None,
) -> int:
    """with_source schreibt die Quellenzeile mit, sobald ein Stichpunkt ankommt.

    Der Nachtrag für leere Begriffe kennt das Fragment aus einer Suche, nicht
    aus einer Zuordnung. Ohne Stichpunkt bleibt die Notiz ohne Quellenzeile.
    """
    register = load_register(roots.register)
    if lauf is None:
        lauf = load_lauf()
    errors = 0
    for record in records:
        begriff = str(record.get("begriff") or "").strip()
        raw_fragment = str(record.get("fragment") or "").strip()
        sections = record.get("sections") or {}
        corrections = record.get("korrekturen") or []
        done = bool(record.get("fertig"))
        row = register.get(begriff)
        if row is None:
            print(f"unbekannt {begriff}")
            errors += 1
            continue
        if not isinstance(sections, dict) or not isinstance(corrections, list):
            print(f"fehler: {begriff}: sections oder korrekturen ungültig", file=sys.stderr)
            errors += 1
            continue
        try:
            fragment = resolve_fragment(roots, raw_fragment)
            path = note_path(roots, row)
            text = path.read_text(encoding="utf-8")
            front, body = split_document(text)
        except (OSError, ValueError, FileNotFoundError) as exc:
            print(f"fehler: {begriff}: {exc}", file=sys.stderr)
            errors += 1
            continue
        status = field_value(front, "status")
        if status in LOCKED_STATUS:
            print(f"gesperrt {begriff} status={status}")
            errors += 1
            continue
        names = set(sections) | {
            str(item.get("abschnitt") or "") for item in corrections if isinstance(item, dict)
        }
        blocked = names & FORBIDDEN_SECTIONS
        unknown = {name for name in names if name and name not in SECTIONS}
        if blocked or unknown:
            print(
                f"fehler: {begriff}: Abschnitt nicht erlaubt: {', '.join(sorted(blocked | unknown))}",
                file=sys.stderr,
            )
            errors += 1
            continue
        try:
            usable_corrections = []
            for item in corrections:
                if not isinstance(item, dict):
                    raise TypeError("Korrektur ist kein Objekt")
                neu = normalize_bullet(str(item.get("neu") or ""))
                if neu and len(neu) > lauf.max_zeichen:
                    print(f"zu-lang {begriff} / {item.get('abschnitt')}")
                    continue
                usable_corrections.append(item)
            sections = cap_sections(begriff, sections, lauf)
            corrected = 0
            for item in usable_corrections:
                body, count = apply_correction(
                    body,
                    str(item.get("abschnitt") or ""),
                    str(item.get("alt") or ""),
                    str(item.get("neu") or ""),
                )
                corrected += count
                if count == 0:
                    print(f"korrektur-offen {begriff} / {item.get('abschnitt')}")
            added = 0
            for title, bullets in sections.items():
                body, count = append_bullets(
                    body,
                    str(title),
                    list(bullets),
                    similar=lauf.wiederholung_schwelle,
                )
                added += count
        except (ValueError, TypeError, AttributeError) as exc:
            print(f"fehler: {begriff}: {exc}", file=sys.stderr)
            errors += 1
            continue
        fragment_rel = vault_rel(roots, fragment)
        linked = ""
        if added == 0 and corrected == 0:
            if not done:
                print(f"leer {begriff} {fragment.name} bleibt offen")
                continue
            print(f"fertig {begriff} {fragment.name}")
        else:
            if status == "platzhalter":
                set_field(front, "status", "entwurf")
            body = drop_placeholder(body)
            if with_source and added:
                line = source_line(roots, fragment)
                if line not in body:
                    body, _ = append_bullets(body, "Quellen und Fundstellen", [line[2:]])
                    linked = line
            set_field(front, "aktualisiert", today())
            print(f"ergänzt {begriff} +{added} ~{corrected}")
        if dry_run:
            continue
        if added or corrected:
            write_document(path, front, body)
        if linked:
            append_ledger(
                roots,
                {
                    "ts": today(),
                    "op": "link",
                    "begriff": begriff,
                    "fragment": fragment_rel,
                    "note": vault_rel(roots, path),
                    "line": linked,
                },
            )
        append_ledger(
            roots,
            {
                "ts": today(),
                "op": "add",
                "begriff": begriff,
                "fragment": fragment_rel,
                "note": vault_rel(roots, path),
                "added": added,
                "corrected": corrected,
                "fertig": done,
            },
        )
    return 1 if errors else 0


def cmd_next(roots: Roots) -> int:
    books = open_books(roots)
    if not books:
        print("keine offenen Bücher")
        return 0
    folder, files = books[0]
    print(f"ordner {vault_rel(roots, folder)}")
    print(f"offen {len(files)}")
    for fragment in files:
        print(vault_rel(roots, fragment))
    return 0


def pending_pairs(roots: Roots) -> list[tuple[str, str, str]]:
    register = load_register(roots.register)
    by_note = note_index(register)
    applied = load_applied(roots)
    rows: list[tuple[str, str, str]] = []
    for path in sorted(roots.notes.rglob("*.md")):
        rel = vault_rel(roots, path)
        begriff = by_note.get(rel)
        if begriff is None:
            continue
        try:
            front, body = split_document(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if field_value(front, "status") in LOCKED_STATUS:
            continue
        for fragment_rel in link_records(body):
            if (begriff, fragment_rel) in applied:
                continue
            rows.append((begriff, fragment_rel, rel))
    return rows


def cmd_pending(roots: Roots) -> int:
    rows = pending_pairs(roots)
    if not rows:
        print("keine offenen Fragmente")
        return 0
    for begriff, fragment_rel, note_rel in rows:
        print(f"{begriff}\t{fragment_rel}\t{note_rel}")
    return 0


def split_groups(items: list, size: int) -> list[list]:
    if size < 1:
        raise ValueError("Shard-Größe fehlt")
    return [items[index : index + size] for index in range(0, len(items), size)]


def display_path(roots: Roots, path: Path) -> str:
    try:
        return path.resolve().relative_to(roots.vault.parent.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def content_bullets(body: list[str]) -> list[str]:
    found: list[str] = []
    for title in SECTIONS:
        if title == "Quellen und Fundstellen":
            continue
        bounds = section_bounds(body, title)
        if bounds is None:
            continue
        start, end = bounds
        for line in body[start + 1 : end]:
            if not line.strip().startswith("- "):
                continue
            text = bullet_text(line)
            if text:
                found.append(text)
    return found


def work_dir(roots: Roots) -> Path:
    return roots.trading / "Pilot" / "data" / "work"


def clear_shard_files(directory: Path, prefix: str) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    ignore = directory / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n!.gitignore\n", encoding="utf-8")
    for path in directory.glob(f"{prefix}-*"):
        if path.is_file():
            path.unlink()


def print_shards(roots: Roots, paths: list[Path], empty: str) -> int:
    if not paths:
        print(empty)
        return 0
    print(f"shards {len(paths)}")
    for path in paths:
        print(display_path(roots, path))
    return 0


def write_link_shards(roots: Roots, lauf: Lauf | None = None) -> list[Path]:
    books = open_books(roots)
    directory = work_dir(roots)
    clear_shard_files(directory, "link")
    if not books:
        return []
    if lauf is None:
        lauf = load_lauf()
    folder, files = books[0]
    taxonomy = roots.trading / "Research" / "Taxonomie" / "Themenstruktur.txt"
    paths: list[Path] = []
    for index, group in enumerate(split_groups(files, lauf.link_shard_size), start=1):
        path = directory / f"link-{index:02d}.md"
        json_path = directory / f"link-{index:02d}.json"
        lines = [
            f"# Link {index}",
            "",
            f"Buch: {vault_rel(roots, folder)}",
            f"JSON: {display_path(roots, json_path)}",
            f"Themenliste: {display_path(roots, taxonomy)}",
            "",
            "Lies die Themenliste einmal. Lies jede Fragmentdatei unten genau einmal, vollständig.",
            "Keine andere Datei. Keine Subagents. Kein Git. Keine Begriffsnotiz anfassen.",
            "Schreibe ein JSON-Array. Pro Fragment genau ein Objekt, in dieser Reihenfolge:",
            '{"fragment": "exakter Pfad", "begriffe": ["Exakter Begriff"]}',
            "Der Fragmentpfad ist der Pfad aus dieser Datei, unverändert.",
            "begriffe bleibt leer, wenn nichts passt. Namen müssen exakt aus der Themenliste stammen.",
            f"Strenge: {lauf.strenge}. {STRENGE_TEXT[lauf.strenge]}",
            f"Höchstens {lauf.max_begriffe} Begriffe. Die wichtigsten zuerst. Das Skript behält nur diese und streicht den Rest.",
            "Keine neuen Begriffe.",
            "",
            "## Fragmente",
            "",
        ]
        for fragment in group:
            lines.append(f"- {vault_rel(roots, fragment)}")
        path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
        paths.append(path)
    return paths


def write_fill_shards(
    roots: Roots,
    lauf: Lauf | None = None,
    *,
    pairs: list[tuple[str, str, str]] | None = None,
    prefix: str = "fill",
    search: dict[str, list[str]] | None = None,
) -> list[Path]:
    """search ist gesetzt, wenn die Paare aus der Suche für leere Begriffe stammen.

    Es trägt je Begriff die Zeilen mit Hauptthema und Suchwörtern.
    """
    if pairs is None:
        pairs = pending_pairs(roots)
    directory = work_dir(roots)
    clear_shard_files(directory, prefix)
    if not pairs:
        return []
    if lauf is None:
        lauf = load_lauf()
    by_fragment: dict[str, list[tuple[str, str]]] = {}
    for begriff, fragment_rel, note_rel in pairs:
        by_fragment.setdefault(fragment_rel, []).append((begriff, note_rel))
    sections = ", ".join(title for title in SECTIONS if title != "Quellen und Fundstellen")
    paths: list[Path] = []
    groups = split_groups(sorted(by_fragment), lauf.fill_shard_size)
    if search is not None:
        groups = groups[: lauf.welle]
    for index, group in enumerate(groups, start=1):
        path = directory / f"{prefix}-{index:02d}.md"
        json_path = directory / f"{prefix}-{index:02d}.json"
        lines = [
            f"# {prefix.capitalize()} {index}",
            "",
            f"JSON: {display_path(roots, json_path)}",
            "",
            "Lies jede Fragmentdatei unten genau einmal, vollständig. Keine andere Datei.",
            "Keine Subagents. Kein Git. Die Notizdateien nicht öffnen.",
            "Schreibe ein JSON-Array. Pro genanntem Begriff genau ein Objekt:",
            '{"begriff": "Exakter Begriff", "fragment": "exakter Pfad", "sections": {"Kernaussagen": ["Ein Fakt."]}, "korrekturen": [], "fertig": true}',
            "fragment ist der Pfad aus der Überschrift, unverändert. begriff ist die Überschrift, unverändert.",
            "Setze fertig immer auf true, auch wenn du Stichpunkte ergänzt.",
            "Steht in dem Fragment nichts Neues, lass sections leer.",
            f"Erlaubte Abschnitte: {sections}.",
            "Eigene Erkenntnisse nicht füllen. Deutsch, ein Fakt pro Stichpunkt. Zahlen, Bedingungen und Ausnahmen vollständig lassen.",
            f"Höchstens {lauf.max_neue_punkte} neue Stichpunkte für diesen Begriff aus diesem Fragment, über alle Abschnitte. Die wichtigsten zuerst.",
            f"Ein Stichpunkt hat höchstens {lauf.max_zeichen} Zeichen. Das Skript streicht darüber hinaus.",
            "Nur Aussagen aus dem gerade gelesenen Fragment. Vorhandene Stichpunkte nicht wiederholen und nicht umformulieren.",
            "Eine Korrektur nur, wenn das Fragment eine vorhandene Aussage ausdrücklich anders sagt.",
            "",
        ]
        if search is not None:
            lines[-1:-1] = [
                "Diese Fragmente hat eine Wortsuche gefunden. Die Notiz des Begriffs ist bisher leer.",
                "Die meisten Treffer benutzen das Wort nur. Dann sections leer lassen. Eine leere Notiz ist besser als eine falsch gefüllte.",
                "Ein Stichpunkt muss etwas über den Begriff selbst sagen: was er ist, wie er entsteht, wann er gilt oder wie er gehandelt wird.",
                "Ein Kursverlauf, ein Datum oder ein Beispiel zu einem anderen Thema, in dem das Wort nur vorkommt, sagt nichts über den Begriff.",
                "Der Begriff ist im Sinn seines Hauptthemas gemeint. Meint das Fragment mit dem Wort etwas anderes oder etwas Allgemeineres, sections leer lassen.",
                "Im Fragment kann der Begriff unter einem der Suchwörter stehen.",
                "Erklärt das Fragment den Begriff, fülle zuerst Kurzdefinition und Kernaussagen. Nichts aus eigenem Wissen.",
            ]
        for fragment_rel in group:
            lines.append(f"## {fragment_rel}")
            lines.append("")
            for begriff, note_rel in sorted(by_fragment[fragment_rel]):
                lines.append(f"### {begriff}")
                lines.append(f"Notiz: {note_rel}")
                if search is not None:
                    lines.extend(search.get(begriff, []))
                lines.append("Vorhanden:")
                bullets: list[str] = []
                try:
                    _front, body = split_document((roots.vault / note_rel).read_text(encoding="utf-8"))
                    bullets = content_bullets(body)
                except (OSError, ValueError):
                    bullets = []
                if not bullets:
                    lines.append("(keine)")
                else:
                    for item in bullets[: lauf.vorhandene_punkte]:
                        short = item if len(item) <= BULLET_CHARS else item[:BULLET_CHARS].rstrip() + "…"
                        lines.append(f"- {short}")
                    extra = len(bullets) - lauf.vorhandene_punkte
                    if extra > 0:
                        lines.append(f"- … {extra} weitere")
                lines.append("")
        path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
        paths.append(path)
    return paths


def cmd_link_shards(roots: Roots) -> int:
    try:
        lauf = require_lauf()
    except RuntimeError as exc:
        print(f"fehler: {exc}", file=sys.stderr)
        return 1
    print(f"app {lauf.app}")
    print(f"branch {lauf.branch}")
    print(f"modell {lauf.zuordnung_modell}")
    print(f"strenge {lauf.strenge}")
    print(f"max_begriffe {lauf.max_begriffe}")
    return print_shards(roots, write_link_shards(roots, lauf), "keine offenen Bücher")


def cmd_fill_shards(roots: Roots) -> int:
    try:
        lauf = require_lauf()
    except RuntimeError as exc:
        print(f"fehler: {exc}", file=sys.stderr)
        return 1
    print(f"app {lauf.app}")
    print(f"branch {lauf.branch}")
    print(f"modell {lauf.ergaenzung_modell}")
    print(f"max_neue_punkte {lauf.max_neue_punkte}")
    return print_shards(roots, write_fill_shards(roots, lauf), "keine offenen Fragmente")


def ledger_rows(roots: Roots):
    if not roots.ledger.is_file():
        return
    with roots.ledger.open(encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def concept_notes(roots: Roots, register: dict[str, dict] | None = None):
    if register is None:
        register = load_register(roots.register)
    rows = sorted((str(row["zielpfad"]).replace("\\", "/"), name, row) for name, row in register.items())
    for rel, name, row in rows:
        path = roots.vault / rel
        try:
            front, body = split_document(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        yield name, rel, path, front, body, row


def filled_lines(body: list[str], title: str) -> list[str]:
    bounds = section_bounds(body, title)
    if bounds is None:
        return []
    start, end = bounds
    return [line for line in body[start + 1 : end] if line.strip()]


def note_is_empty(body: list[str]) -> bool:
    return not any(filled_lines(body, title) for title in (*CONTENT_SECTIONS, *FORBIDDEN_SECTIONS))


def inventory_path(roots: Roots) -> Path:
    return roots.trading / "Pilot" / "data" / "leere-notizen.json"


def write_inventory(roots: Roots) -> dict:
    """Leere Notizen und leere Abschnitte, aus den Notizen selbst gelesen."""
    no_source = {
        str(row.get("begriff")) for row in ledger_rows(roots) if row.get("op") == "keine-quelle"
    }
    empty: list[dict] = []
    partial: list[dict] = []
    for name, rel, _path, _front, body, row in concept_notes(roots):
        if note_is_empty(body):
            empty.append(
                {
                    "begriff": name,
                    "hauptthema": Path(rel).parent.name,
                    "prioritaet": str(row.get("prioritaet") or ""),
                    "notiz": rel,
                    "quelle": "keine" if name in no_source else "offen",
                }
            )
            continue
        missing = [title for title in CONTENT_SECTIONS if not filled_lines(body, title)]
        if missing:
            partial.append({"begriff": name, "notiz": rel, "leere_abschnitte": missing})
    data = {
        "hinweis": (
            "Erzeugt von apply_update.py bestand. Nicht von Hand ändern. "
            "leer = Notiz ohne einen einzigen Stichpunkt. quelle offen = noch nicht in den Büchern gesucht, "
            "keine = gesucht und nichts gefunden."
        ),
        "stand": today(),
        "anzahl_leer": len(empty),
        "leer": empty,
        "teilweise_leer": partial,
    }
    path = inventory_path(roots)
    try:
        old = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        old = None
    # Nur das Datum allein ist keine Änderung und gibt keinen Commit.
    if not isinstance(old, dict) or {**old, "stand": ""} != {**data, "stand": ""}:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return data


def cmd_bestand(roots: Roots) -> int:
    data = write_inventory(roots)
    without = sum(1 for row in data["leer"] if row["quelle"] == "keine")
    print(f"leer {len(data['leer'])} offen {len(data['leer']) - without} keine-quelle {without}")
    print(f"teilweise-leer {len(data['teilweise_leer'])}")
    print(display_path(roots, inventory_path(roots)))
    return 0


def topic_number(note_rel: str) -> int:
    try:
        return int(Path(note_rel).parent.name[:2])
    except ValueError:
        return 0


def note_bullets(body: list[str]) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    for title in CONTENT_SECTIONS:
        for line in filled_lines(body, title):
            if line.strip().startswith("- "):
                found.append((title, bullet_text(line)))
    return found


def bullets_hash(bullets: list[tuple[str, str]]) -> str:
    joined = "\n".join(f"{title}\t{text}" for title, text in bullets)
    return hashlib.sha1(joined.encode("utf-8")).hexdigest()


def open_dedup_notes(roots: Roots) -> dict[int, tuple[list[tuple[str, str, list]], int]]:
    """Je Hauptthema die Notizen, deren Stichpunkte seit dem letzten Durchgang anders sind."""
    done = {
        str(row.get("note")): str(row.get("stand"))
        for row in ledger_rows(roots)
        if row.get("op") == "dedup-fertig"
    }
    topics: dict[int, tuple[list[tuple[str, str, list]], int]] = {}
    for name, rel, _path, front, body, _row in concept_notes(roots):
        if field_value(front, "status") in LOCKED_STATUS:
            continue
        bullets = note_bullets(body)
        if len(bullets) < 2:
            continue
        open_notes, total = topics.get(topic_number(rel), ([], 0))
        if done.get(rel) != bullets_hash(bullets):
            open_notes.append((name, rel, bullets))
        topics[topic_number(rel)] = (open_notes, total + 1)
    return topics


def similarity_order(texts: list[str]) -> list[int]:
    """Reiht ähnliche Stichpunkte nebeneinander, damit ein Schnitt sie selten trennt."""
    tokens = [content_tokens(text) for text in texts]
    remaining = list(range(len(texts)))
    order = [remaining.pop(0)]
    while remaining:
        current = tokens[order[-1]]
        best_position, best = 0, 0.0
        if current:
            for position, index in enumerate(remaining):
                shared = len(current & tokens[index])
                if not shared:
                    continue
                score = shared / len(current | tokens[index])
                if score > best:
                    best_position, best = position, score
        order.append(remaining.pop(best_position))
    return order


def cut_parts(bullets: list[tuple[str, str]], limit: int) -> list[list[tuple[str, str]]]:
    size = sum(len(text) for _title, text in bullets)
    if size <= limit:
        return [bullets]
    # Gleich große Teile statt voller Teile und eines kleinen Rests.
    count = -(-size // limit)
    parts: list[list[tuple[str, str]]] = [[]]
    used = 0
    for index in similarity_order([text for _title, text in bullets]):
        if used >= size / count and len(parts) < count:
            parts.append([])
            used = 0
        parts[-1].append(bullets[index])
        used += len(bullets[index][1])
    return parts


DEDUP_RULES = (
    "Unten stehen Stichpunkte aus Begriffsnotizen. Jede Zeile hat eine Kennung, den Abschnitt in eckigen Klammern und den Text.",
    "Lies jede Zeile genau einmal. Keine andere Datei. Keine Subagents. Kein Git. Die Notizdateien nicht öffnen.",
    "",
    "Suche innerhalb eines Begriffs Stichpunkte, die dieselbe Aussage machen. Das gilt auch über Abschnitte hinweg.",
    "Schreibe ein JSON-Array. Pro Gruppe genau ein Objekt:",
    '{"alt": ["n12", "n40"], "neu": "Ein Stichpunkt, der alles aus n12 und n40 enthält."}',
    "Gibt es keine Gruppe, schreibe [].",
    "",
    "Der Inhalt hat Vorrang vor der Kürze:",
    "- Eine Gruppe nur, wenn die Stichpunkte dieselbe Aussage machen oder einer vollständig in einem anderen enthalten ist. Dasselbe Thema reicht nicht.",
    "- neu enthält jede Tatsache, Zahl, Bedingung, Ausnahme und Einschränkung, jeden Namen und jedes Beispiel aus allen Stichpunkten der Gruppe. Nichts weglassen, nichts abschwächen, nichts verallgemeinern.",
    "- Enthält ein Stichpunkt der Gruppe schon alles, ist neu genau dieser Stichpunkt, wörtlich.",
    "- Sonst nimm den vollständigsten Stichpunkt als Grundlage und ergänze nur, was ihm aus den anderen fehlt.",
    "- Erhalten bleibt die Information, nicht der Wortlaut. Zwei Formulierungen derselben Aussage ergeben in neu eine Formulierung.",
    "- neu sagt jede Aussage genau einmal. Die Stichpunkte nicht aneinanderhängen: was in mehreren steht, steht in neu einmal, was nur in einem steht, kommt dazu.",
    "- neu besteht aus vollständigen deutschen Sätzen. Kein Stückwerk aus Satzteilen beider Stichpunkte und keine Doppelung wie Volume-Price-Analyse und Volumen-Preis-Analyse.",
    "- Spart neu weniger als die Hälfte des kürzesten Stichpunkts der Gruppe, sind es keine Dubletten. Dann keine Gruppe.",
    "- Nichts hinzufügen, was in keinem Stichpunkt der Gruppe steht. Kein eigenes Wissen.",
    "- Keine Gruppe bei Spiegelaussagen: Aufwärts und Abwärts, Kauf und Verkauf, Hoch und Tief, bullisch und bärisch.",
    "- Keine Gruppe, wenn sich Zahlen, Bedingungen oder Schlussfolgerungen unterscheiden. Das sind unterschiedliche Quellenpositionen, beide bleiben stehen.",
    "- Keine Gruppe aus verschiedenen Beispielen, auch wenn sie dieselbe Regel zeigen.",
    "- Keine Gruppe über zwei Begriffe hinweg. Im Zweifel keine Gruppe.",
    "- Jede Kennung steht höchstens in einer Gruppe.",
    f"- neu ist ein einzelner Stichpunkt auf Deutsch mit höchstens {MAX_BULLET_CHARS} Zeichen.",
    '- Optional "abschnitt": der Abschnitt, in dem neu stehen soll. Er muss der Abschnitt eines Stichpunkts der Gruppe sein. Ohne Angabe steht neu am Platz des ersten Stichpunkts.',
    "Das Skript prüft Zahlen, Länge und neue Wörter. Es lehnt eine Gruppe ab, die etwas verliert oder hinzufügt.",
)


def write_dedup_shards(
    roots: Roots,
    lauf: Lauf,
    number: int,
    notes: list[tuple[str, str, list]],
) -> tuple[list[Path], int]:
    """Schneidet eine Welle. Gibt die Shards und die Zahl der danach noch offenen Notizen zurück."""
    directory = work_dir(roots)
    clear_shard_files(directory, "dedup")
    shards: list[list[tuple[str, str, int, int, list]]] = []
    current: list[tuple[str, str, int, int, list]] = []
    used = 0
    taken = 0
    for name, rel, bullets in notes:
        if len(shards) + bool(current) >= lauf.welle:
            break
        parts = cut_parts(bullets, lauf.dedup_zeichen)
        for part_number, part in enumerate(parts, start=1):
            size = sum(len(text) for _title, text in part)
            if current and used + size > lauf.dedup_zeichen:
                shards.append(current)
                current, used = [], 0
            current.append((name, rel, part_number, len(parts), part))
            used += size
        taken += 1
    if current:
        shards.append(current)
    paths: list[Path] = []
    state: dict = {"thema": number, "erledigt": [], "notes": {}}
    for index, shard in enumerate(shards, start=1):
        stem = f"dedup-{index:02d}"
        path = directory / f"{stem}.md"
        lines = [f"# Dedup {index}", "", f"JSON: {display_path(roots, directory / f'{stem}.json')}", ""]
        lines.extend(DEDUP_RULES)
        bullets_map: dict[str, dict] = {}
        counter = 0
        for name, rel, part_number, part_count, part in shard:
            state["notes"].setdefault(rel, [])
            if stem not in state["notes"][rel]:
                state["notes"][rel].append(stem)
            suffix = f" (Teil {part_number} von {part_count})" if part_count > 1 else ""
            lines.extend(["", f"## Begriff: {name}{suffix}", ""])
            for title, text in part:
                counter += 1
                key = f"n{counter}"
                bullets_map[key] = {"note": rel, "begriff": name, "abschnitt": title, "text": text}
                lines.append(f"{key} [{title}] {text}")
        path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
        (directory / f"{stem}.map.json").write_text(
            json.dumps(bullets_map, ensure_ascii=False), encoding="utf-8"
        )
        paths.append(path)
    (directory / "dedup-state.json").write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
    return paths, len(notes) - taken


def cmd_dedup_shards(roots: Roots, number: int | None) -> int:
    try:
        lauf = require_lauf()
    except RuntimeError as exc:
        print(f"fehler: {exc}", file=sys.stderr)
        return 1
    topics = open_dedup_notes(roots)
    if number not in topics:
        for topic, (open_notes, total) in sorted(topics.items()):
            print(f"thema {topic:02d} offen {len(open_notes)} von {total}")
        if number is None:
            return 0
        print(f"fehler: Hauptthema {number} gibt es nicht", file=sys.stderr)
        return 2
    inventory = write_inventory(roots)
    paths, rest = write_dedup_shards(roots, lauf, number, topics[number][0])
    print(f"app {lauf.app}")
    print(f"branch {lauf.branch}")
    print(f"modell {lauf.dedup_modell}")
    print(f"leere-notizen {inventory['anzahl_leer']}")
    if paths:
        print(f"danach-offen {rest}")
    return print_shards(roots, paths, f"thema {number:02d} fertig")


NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)*")


def numbers_in(text: str) -> set[str]:
    return {match.replace(",", ".") for match in NUMBER_RE.findall(text)}


def word_stems(text: str) -> set[str]:
    return {word[:5] for word in content_tokens(text)}


def dedup_reject(texts: list[str], neu: str, lauf: Lauf) -> str:
    """Grund, aus dem eine Gruppe abgelehnt wird. Leer heißt angenommen."""
    if not neu:
        return "neu fehlt"
    if len(neu) > MAX_BULLET_CHARS:
        return "zu lang"
    # Echte Dubletten sparen etwa einen ganzen Stichpunkt. Wer kaum kürzt, hat nur aneinandergehängt.
    if len(neu) > sum(len(text) for text in texts) - min(len(text) for text in texts) / 2:
        return "spart zu wenig"
    if numbers_in(neu) != set().union(*(numbers_in(text) for text in texts)):
        return "zahlen weichen ab"
    new = word_stems(neu)
    old = set().union(*(word_stems(text) for text in texts))
    if new and len(new - old) / len(new) > lauf.dedup_neue_woerter:
        return "neue wörter"
    # Aneinandergehängte Stichpunkte sagen dasselbe zweimal und sind keine Zusammenführung.
    sentences = [part for part in re.split(r"(?<=[.;!?])\s+", neu) if part]
    for index, sentence in enumerate(sentences):
        if any(too_similar(sentence, other, 0.5) for other in sentences[:index]):
            return "wiederholt sich"
    return ""


def cmd_dedup(roots: Roots, json_path: Path, *, dry_run: bool, lauf: Lauf | None = None) -> int:
    if lauf is None:
        lauf = load_lauf()
    stem = json_path.stem
    try:
        bullets_map = json.loads(json_path.with_name(f"{stem}.map.json").read_text(encoding="utf-8"))
        records = load_records(json_path)
    except (OSError, ValueError) as exc:
        print(f"fehler: {stem}: {exc}", file=sys.stderr)
        return 1
    used: set[str] = set()
    by_note: dict[str, list[tuple[list[dict], str, str]]] = {}
    for record in records:
        keys = record.get("alt") if isinstance(record, dict) else None
        if not isinstance(keys, list) or len(set(map(str, keys))) < 2 or len(set(map(str, keys))) != len(keys):
            print(f"abgelehnt alt ungültig {keys}")
            continue
        keys = [str(key) for key in keys]
        entries = [bullets_map.get(key) for key in keys]
        if any(entry is None for entry in entries) or used & set(keys):
            print(f"abgelehnt kennung unbekannt oder doppelt {keys}")
            continue
        if len({entry["note"] for entry in entries}) != 1:
            print(f"abgelehnt zwei begriffe {keys}")
            continue
        neu = normalize_bullet(str(record.get("neu") or ""))
        reason = dedup_reject([entry["text"] for entry in entries], neu, lauf)
        if reason:
            print(f"abgelehnt {reason} {keys}")
            continue
        used.update(keys)
        by_note.setdefault(entries[0]["note"], []).append(
            (entries, neu, str(record.get("abschnitt") or ""))
        )
    for rel, groups in by_note.items():
        path = roots.vault / rel
        try:
            front, body = split_document(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"fehler: {rel}: {exc}", file=sys.stderr)
            continue
        if field_value(front, "status") in LOCKED_STATUS:
            print(f"gesperrt {groups[0][0][0]['begriff']}")
            continue
        free: dict[tuple[str, str], list[int]] = {}
        for title in CONTENT_SECTIONS:
            bounds = section_bounds(body, title)
            if bounds is None:
                continue
            for index in range(bounds[0] + 1, bounds[1]):
                if body[index].strip().startswith("- "):
                    free.setdefault((title, bullet_text(body[index])), []).append(index)
        replace: dict[int, str] = {}
        delete: set[int] = set()
        rows: list[dict] = []
        saved = 0
        for entries, neu, wanted in groups:
            wants = [(entry["abschnitt"], entry["text"]) for entry in entries]
            # Zwei Kennungen mit demselben Text im selben Abschnitt brauchen zwei Zeilen.
            if any(len(free.get(key, [])) < wants.count(key) for key in set(wants)):
                print(f"abgelehnt veraltet {entries[0]['begriff']}: {entries[0]['text'][:60]}")
                continue
            positions = sorted((free[key].pop(0), key[0]) for key in wants)
            sections = {title for _index, title in positions}
            target = wanted if wanted in sections else positions[0][1]
            keep = next(index for index, title in positions if title == target)
            replace[keep] = f"- {neu}"
            delete.update(index for index, _title in positions if index != keep)
            saved += sum(len(entry["text"]) for entry in entries) - len(neu)
            rows.append(
                {
                    "ts": today(),
                    "op": "dedup",
                    "begriff": entries[0]["begriff"],
                    "note": rel,
                    "abschnitt": target,
                    "alt": [{"abschnitt": title, "text": text} for title, text in wants],
                    "neu": neu,
                }
            )
        if not rows:
            continue
        print(f"zusammengeführt {rows[0]['begriff']} gruppen {len(rows)} stichpunkte -{len(delete)} zeichen -{saved}")
        if dry_run:
            continue
        body = [replace.get(index, line) for index, line in enumerate(body) if index not in delete]
        set_field(front, "aktualisiert", today())
        write_document(path, front, body)
        for row in rows:
            append_ledger(roots, row)
    if dry_run:
        return 0
    state_path = json_path.with_name("dedup-state.json")
    try:
        state = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        state = {"erledigt": [], "notes": {}}
    if stem not in state["erledigt"]:
        state["erledigt"].append(stem)
    state_path.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
    # Eine große Notiz liegt in mehreren Shards. Fertig ist sie erst, wenn alle angewendet sind.
    for rel in sorted({entry["note"] for entry in bullets_map.values()}):
        if set(state["notes"].get(rel, [stem])) - set(state["erledigt"]):
            continue
        try:
            _front, body = split_document((roots.vault / rel).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        append_ledger(
            roots,
            {"ts": today(), "op": "dedup-fertig", "note": rel, "stand": bullets_hash(note_bullets(body))},
        )
    return 0


def matching_path(roots: Roots) -> Path:
    return roots.trading / "Pilot" / "data" / "matching-liste.md"


def candidates_path(roots: Roots) -> Path:
    return work_dir(roots) / "such-kandidaten.json"


def load_candidates(roots: Roots) -> dict[str, dict]:
    try:
        data = json.loads(candidates_path(roots).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def write_such_shards(roots: Roots, lauf: Lauf) -> tuple[list[Path], int]:
    directory = work_dir(roots)
    clear_shard_files(directory, "such")
    register = load_register(roots.register)
    waiting = [row for row in write_inventory(roots)["leer"] if row["quelle"] == "offen"]
    waiting.sort(key=lambda row: (PRIORITY_ORDER.get(row["prioritaet"], 9), row["notiz"]))
    batch = waiting[: lauf.leere_pro_lauf]
    matching = matching_path(roots)
    paths: list[Path] = []
    for index, group in enumerate(split_groups(batch, lauf.such_shard_size), start=1):
        path = directory / f"such-{index:02d}.md"
        lines = [
            f"# Such {index}",
            "",
            f"JSON: {display_path(roots, directory / f'such-{index:02d}.json')}",
            f"Matching-Liste: {display_path(roots, matching) if matching.is_file() else 'fehlt'}",
            "",
            "Unten stehen Begriffe, deren Notiz leer ist. Gesucht ist, unter welchen Wörtern und in welchen Kapiteln die Bücher sie behandeln.",
            "Die Bücher sind überwiegend englisch. Die Matching-Liste enthält je Buchordner das Inhaltsverzeichnis.",
            "Lies die Matching-Liste einmal ganz, falls sie da ist. Sie ist lang, lies sie wenn nötig in mehreren Teilen. Keine andere Datei. Keine Subagents. Kein Git. Keine Begriffsnotiz anfassen.",
            "Schreibe ein JSON-Array. Pro Begriff genau ein Objekt, in dieser Reihenfolge:",
            '{"begriff": "Exakter Begriff", "suchwoerter": ["all-time high", "record high"], "kapitel": [{"buch": "ordnername", "von": 93, "bis": 115}]}',
            "begriff ist der Name aus dieser Datei, unverändert.",
            "suchwoerter: die englische Fachbezeichnung, Synonyme, Schreibvarianten und Abkürzungen, unter denen ein Fachbuch genau diesen Begriff nennt. Höchstens 8.",
            "Ein Suchwort bezeichnet genau diesen Begriff im Sinn seines Hauptthemas. Kein Oberbegriff, kein verwandter Begriff und kein allgemeines Wort.",
            "Für Buy-Side Liquidity also nicht liquidity, für Imbalance Zone nicht imbalance.",
            "kapitel: Kapitel aus der Matching-Liste, deren Titel diesen Begriff oder sein direktes Oberthema nennt. Höchstens 4.",
            "buch ist der Ordnername aus der Überschrift der Liste. von ist die Zahl am Ende der Kapitelzeile, bis die Zahl am Ende der Zeile des nächsten Kapitels.",
            "Nimm das engste passende Unterkapitel. Eine Zeile ohne Zahl am Ende taugt nicht als Kapitel.",
            "kapitel bleibt leer, wenn die Liste fehlt, das Buch kein Inhaltsverzeichnis hat oder kein Titel passt. Nicht raten.",
            "Hier wird nur gesucht. Schreibe nichts über den Inhalt des Begriffs.",
            "",
            "## Begriffe",
            "",
        ]
        for row in group:
            unterthema = str(register.get(row["begriff"], {}).get("unterthema") or "")
            lines.append(
                f"- {row['begriff']} (Hauptthema {row['hauptthema']}, Unterthema {unterthema}, Priorität {row['prioritaet']})"
            )
        path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
        paths.append(path)
    return paths, len(waiting)


def cmd_such_shards(roots: Roots) -> int:
    try:
        lauf = require_lauf()
    except RuntimeError as exc:
        print(f"fehler: {exc}", file=sys.stderr)
        return 1
    paths, waiting = write_such_shards(roots, lauf)
    print(f"app {lauf.app}")
    print(f"branch {lauf.branch}")
    print(f"modell {lauf.zuordnung_modell}")
    print(f"leer-offen {waiting}")
    return print_shards(roots, paths, "keine offenen leeren Begriffe")


def word_patterns(words: list[str]) -> list[re.Pattern[str]]:
    """Ein Muster für alle Suchwörter und eines für kurze Abkürzungen.

    Eine Abkürzung wie FVG zählt nur in Großbuchstaben, sonst trifft sie Füllwörter.
    Bindestrich, Leerzeichen und Zusammenschreibung gelten als dieselbe Schreibweise.
    """
    groups: dict[int, list[str]] = {}
    for word in words:
        parts = [re.escape(part) for part in re.split(r"[\s\-–]+", word.strip()) if part]
        if len("".join(parts)) < 3:
            continue
        flags = 0 if word.isupper() and len(word) <= 5 else re.IGNORECASE
        groups.setdefault(flags, []).append(r"[\s\-–]*".join(parts))
    return [
        re.compile(
            r"(?<![A-Za-zÄÖÜäöüß0-9])(?:" + "|".join(found) + r")(?:e?s)?(?![A-Za-zÄÖÜäöüß0-9])",
            flags,
        )
        for flags, found in groups.items()
    ]


def page_span(name: str) -> tuple[int, int] | None:
    found = re.search(r"-p(\d+)-p(\d+)\.md$", name)
    return (int(found.group(1)), int(found.group(2))) if found else None


def chapter_fragments(roots: Roots, chapter: object, tolerance: int) -> list[str]:
    """Fragmente zu einer Kapitelangabe aus der Matching-Liste.

    Die Liste nennt PDF-Seiten, dieselbe Zählung wie der Fragmentname.
    Die Toleranz am Ende fängt eine um wenige Seiten verrutschte Kapitelgrenze ab.
    """
    if not isinstance(chapter, dict):
        return []
    book = str(chapter.get("buch") or "").strip()
    try:
        start = int(chapter.get("von"))
        end = int(chapter.get("bis") or start)
    except (TypeError, ValueError):
        return []
    folder = roots.blocks / book
    if not book or Path(book).name != book or not folder.is_dir():
        print(f"buch-unbekannt {book}")
        return []
    found = []
    for fragment in sorted(folder.glob("*.md")):
        span = page_span(fragment.name)
        if span and span[0] <= max(start, end) + tolerance and span[1] >= start:
            found.append(vault_rel(roots, fragment))
    return found


def cmd_kandidaten(roots: Roots, records: list[dict], lauf: Lauf | None = None) -> int:
    if lauf is None:
        lauf = load_lauf()
    register = load_register(roots.register)
    tried = load_applied(roots)
    state = load_candidates(roots)
    texts = {
        vault_rel(roots, path): " ".join(path.read_text(encoding="utf-8").split())
        for path in sorted(roots.blocks.rglob("*.md"))
    }
    errors = 0
    for record in records:
        begriff = str(record.get("begriff") or "").strip() if isinstance(record, dict) else ""
        if begriff not in register:
            print(f"unbekannt {begriff}")
            errors += 1
            continue
        words = [begriff]
        given = record.get("suchwoerter") or []
        for word in given if isinstance(given, list) else []:
            word = " ".join(str(word).split())
            if word and word.lower() not in {item.lower() for item in words}:
                words.append(word)
        words = words[:9]
        patterns = word_patterns(words)
        counted = []
        for rel, text in texts.items():
            count = sum(len(pattern.findall(text)) for pattern in patterns)
            if count and (begriff, rel) not in tried:
                counted.append((-count, rel))
        by_text = [rel for _count, rel in sorted(counted)]
        by_chapter: list[str] = []
        chapters = record.get("kapitel") or []
        for chapter in chapters[:4] if isinstance(chapters, list) else []:
            for rel in chapter_fragments(roots, chapter, lauf.seitenversatz):
                if rel not in by_chapter and (begriff, rel) not in tried:
                    by_chapter.append(rel)
        # Die Hälfte der Plätze gehört den stärksten Texttreffern, der Rest zuerst den Kapiteln.
        half = (lauf.max_fragmente + 1) // 2
        chosen = by_text[:half]
        for rel in by_chapter + by_text[half:]:
            if len(chosen) >= lauf.max_fragmente:
                break
            if rel not in chosen:
                chosen.append(rel)
        state[begriff] = {"suchwoerter": words, "fragmente": chosen}
        print(f"kandidaten {begriff} {len(chosen)} (text {len(by_text)}, kapitel {len(by_chapter)})")
    candidates_path(roots).write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if errors else 0


def mark_no_source(body: list[str]) -> list[str]:
    line = (
        f"{NO_SOURCE_PREFIX} In den ausgewerteten Büchern steht nichts zu diesem Begriff "
        f"(Suche vom {today()})."
    )
    body = [item for item in body if not item.strip().startswith(NO_SOURCE_PREFIX)]
    for index, item in enumerate(body):
        if item.strip() == "> [!info] Platzhalter":
            end = index + 1
            while end < len(body) and body[end].startswith(">"):
                end += 1
            return body[:end] + [line] + body[end:]
    for index, item in enumerate(body):
        if item.startswith("# "):
            return body[: index + 1] + ["", "> [!info] Platzhalter", line] + body[index + 1 :]
    return body


def cmd_fund_shards(roots: Roots, lauf: Lauf | None = None) -> int:
    if lauf is None:
        try:
            lauf = require_lauf()
        except RuntimeError as exc:
            print(f"fehler: {exc}", file=sys.stderr)
            return 1
    register = load_register(roots.register)
    state = load_candidates(roots)
    applied = load_applied(roots)
    pairs = [
        (begriff, rel, str(register[begriff]["zielpfad"]).replace("\\", "/"))
        for begriff, info in state.items()
        if begriff in register
        for rel in info.get("fragmente", [])
        if (begriff, rel) not in applied
    ]
    print(f"app {lauf.app}")
    print(f"branch {lauf.branch}")
    print(f"modell {lauf.ergaenzung_modell}")
    search = {
        begriff: [
            f"Hauptthema: {Path(str(register[begriff]['zielpfad'])).parent.name}, "
            f"Unterthema: {register[begriff].get('unterthema') or ''}",
            f"Suchwörter: {', '.join(info.get('suchwoerter') or [begriff])}",
        ]
        for begriff, info in state.items()
        if begriff in register
    }
    paths = write_fill_shards(roots, lauf, pairs=pairs, prefix="fund", search=search)
    if paths:
        return print_shards(roots, paths, "")
    # Alle Kandidaten sind gelesen. Was jetzt noch leer ist, hat in den Büchern keine Quelle.
    for begriff, info in sorted(state.items()):
        if begriff not in register:
            continue
        try:
            path = note_path(roots, register[begriff])
            front, body = split_document(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not note_is_empty(body) or field_value(front, "status") in LOCKED_STATUS:
            continue
        write_document(path, front, mark_no_source(body))
        append_ledger(
            roots,
            {
                "ts": today(),
                "op": "keine-quelle",
                "begriff": begriff,
                "note": vault_rel(roots, path),
                "suchwoerter": info.get("suchwoerter", []),
                "gelesen": len(info.get("fragmente", [])),
            },
        )
        print(f"keine-quelle {begriff}")
    candidates_path(roots).unlink(missing_ok=True)
    inventory = write_inventory(roots)
    waiting = sum(1 for row in inventory["leer"] if row["quelle"] == "offen")
    print(f"leer {inventory['anzahl_leer']} offen {waiting}")
    print("keine offenen Fundstellen")
    return 0


def allowed_work_path(path: str) -> bool:
    path = path.replace("\\", "/").lstrip("./")
    if path in {LEDGER_REL, APPLY_REL, PARAMETER_REL, EMPTY_REL, MATCHING_REL}:
        return True
    return path.startswith(NOTES_PREFIX)


def parse_status_z(raw: str) -> list[str]:
    paths: list[str] = []
    index = 0
    parts = raw.split("\0")
    while index < len(parts):
        entry = parts[index]
        index += 1
        if len(entry) < 4:
            continue
        status = entry[:2]
        paths.append(entry[3:])
        if "R" in status or "C" in status:
            index += 1
    return paths


def selectable_paths(raw: str) -> list[str]:
    return [path for path in parse_status_z(raw) if allowed_work_path(path)]


def repo_root() -> Path:
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        cwd=Path(__file__).resolve().parent,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0 or not result.stdout.strip():
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(detail or "git rev-parse fehlgeschlagen")
    return Path(result.stdout.strip())


def git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=repo,
        text=True,
        capture_output=True,
        check=False,
    )


def git_text(repo: Path, *args: str) -> str:
    result = git(repo, *args)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"git {' '.join(args)}: {detail}")
    return result.stdout


def current_branch(repo: Path) -> str:
    return git_text(repo, "rev-parse", "--abbrev-ref", "HEAD").strip()


def stash_tracked(repo: Path) -> bool:
    dirty = False
    for line in git_text(repo, "status", "--porcelain").splitlines():
        if line and not line.startswith("??"):
            dirty = True
            break
    if not dirty:
        return False
    result = git(repo, "stash", "push", "-m", "finvault-prepare")
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"git stash: {detail}")
    return True


def pop_stash(repo: Path) -> None:
    result = git(repo, "stash", "pop")
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"git stash pop: {detail}")


def checkout_work_branch(repo: Path, branch: str) -> None:
    if current_branch(repo) == branch:
        return
    stashed = stash_tracked(repo)
    try:
        exists = git(repo, "show-ref", "--verify", "--quiet", f"refs/heads/{branch}")
        if exists.returncode == 0:
            checkout = git(repo, "checkout", branch)
        else:
            checkout = git(repo, "checkout", "-B", branch, f"origin/{branch}")
        if checkout.returncode != 0:
            detail = (checkout.stderr or checkout.stdout).strip()
            raise RuntimeError(f"Wechsel auf {branch}: {detail}")
    except Exception:
        if stashed:
            git(repo, "stash", "pop")
        raise
    if stashed:
        pop_stash(repo)


def cmd_prepare() -> int:
    try:
        lauf = require_lauf()
        repo = repo_root()
        fetch = git(repo, "fetch", "origin", lauf.branch)
        if fetch.returncode != 0:
            detail = (fetch.stderr or fetch.stdout).strip()
            raise RuntimeError(f"git fetch: {detail}")
        checkout_work_branch(repo, lauf.branch)
        pull = git(repo, "pull", "--rebase", "--autostash", "origin", lauf.branch)
        if pull.returncode != 0:
            detail = (pull.stderr or pull.stdout).strip()
            raise RuntimeError(f"git pull: {detail}")
        head = git_text(repo, "rev-parse", "--short", "HEAD").strip()
    except RuntimeError as exc:
        print(f"fehler: {exc}", file=sys.stderr)
        return 1
    print(f"app {lauf.app}")
    print(f"branch {lauf.branch} {head}")
    return 0


def push_work_branch(repo: Path, branch: str) -> None:
    last_detail = ""
    for _attempt in range(2):
        pull = git(repo, "pull", "--rebase", "--autostash", "origin", branch)
        if pull.returncode != 0:
            detail = (pull.stderr or pull.stdout).strip()
            raise RuntimeError(f"git pull: {detail}")
        push = git(repo, "push", "-u", "origin", f"HEAD:{branch}")
        if push.returncode == 0:
            return
        last_detail = (push.stderr or push.stdout).strip()
    raise RuntimeError(f"git push: {last_detail}")


def cmd_publish(message: str) -> int:
    message = " ".join(message.split())
    if not message:
        print("fehler: Commit-Nachricht fehlt", file=sys.stderr)
        return 2
    try:
        lauf = require_lauf()
        repo = repo_root()
        if current_branch(repo) != lauf.branch:
            print(
                f"fehler: Branch ist {current_branch(repo)}. Zuerst prepare.",
                file=sys.stderr,
            )
            return 2
        raw = git_text(repo, "status", "--porcelain", "-z")
        paths = selectable_paths(raw)
        if not paths:
            print("nichts zu committen")
            return 0
        add = git(repo, "add", "--", *paths)
        if add.returncode != 0:
            detail = (add.stderr or add.stdout).strip()
            raise RuntimeError(f"git add: {detail}")
        commit = git(repo, "commit", "-m", message)
        if commit.returncode != 0:
            detail = (commit.stderr or commit.stdout).strip()
            raise RuntimeError(f"git commit: {detail}")
        if commit.stdout.strip():
            print(commit.stdout.strip())
        push_work_branch(repo, lauf.branch)
        head = git_text(repo, "rev-parse", "--short", "HEAD").strip()
    except RuntimeError as exc:
        print(f"fehler: {exc}", file=sys.stderr)
        return 1
    print(f"app {lauf.app}")
    print(f"gepusht {lauf.branch} {head}")
    return 0


def self_test() -> int:
    sample = (
        " M 01_Dateiarchitektur_Finanzen/Trading/Notes/A.md\0"
        "?? 02_n8n Flows/Jakob/x\0"
        " D 02_n8n Flows/Dockerfile\0"
        "M  01_Dateiarchitektur_Finanzen/Trading/Pilot/pipeline/apply_update.py\0"
        "R  01_Dateiarchitektur_Finanzen/Trading/Pilot/data/ledger.jsonl\0"
        "01_Dateiarchitektur_Finanzen/Trading/Notes/Old.md\0"
    )
    chosen = selectable_paths(sample)
    expected = [
        "01_Dateiarchitektur_Finanzen/Trading/Notes/A.md",
        APPLY_REL,
        LEDGER_REL,
    ]
    if chosen != expected:
        raise SystemExit(f"Publish-Auswahl falsch: {chosen}")
    if not allowed_work_path(PARAMETER_REL):
        raise SystemExit("parameter.json wird nicht veröffentlicht")
    if split_groups(["a", "b", "c", "d", "e"], 3) != [["a", "b", "c"], ["d", "e"]]:
        raise SystemExit("Shard-Schnitt falsch")
    if detect_runtime({"FINVAULT_APP": "claude", "CURSOR_AGENT": "1"}) != "claude":
        raise SystemExit("explizite Anwendung verliert")
    if detect_runtime({"CLAUDECODE": "1", "CURSOR_AGENT": "1"}) != "claude":
        raise SystemExit("Claude wurde nicht erkannt")
    if detect_runtime({"CURSOR_AGENT": "1"}) != "cursor":
        raise SystemExit("Cursor wurde nicht erkannt")
    if detect_runtime({}, "alex/features") != "claude":
        raise SystemExit("Branch alex wurde nicht erkannt")
    if detect_runtime({}, "jakob/features") != "cursor":
        raise SystemExit("Branch jakob wurde nicht erkannt")
    if clamp_modell("grok-4.7-high-fast", "grok-4.7-high", CURSOR_MODELS) != "grok-4.7-high":
        raise SystemExit("fast-modell wurde akzeptiert")
    if clamp_modell("sonnet", "opus", CLAUDE_MODELS) != "sonnet":
        raise SystemExit("sonnet abgelehnt")
    if clamp_modell("grok-4.7-medium", "sonnet", CLAUDE_MODELS) != "sonnet":
        raise SystemExit("grok wurde in Claude akzeptiert")
    cursor = load_lauf({"CURSOR_AGENT": "1"})
    claude = load_lauf({"CLAUDECODE": "1"})
    if cursor.app != "cursor" or cursor.branch != "jakob/features" or cursor.zuordnung_modell != "grok-4.7-medium":
        raise SystemExit(f"Cursor-Profil falsch: {cursor}")
    if claude.app != "claude" or claude.branch != "alex/features" or claude.ergaenzung_modell != "opus":
        raise SystemExit(f"Claude-Profil falsch: {claude}")
    kept, extra = limit_names(["A", " A", "B", "", "C"], 2)
    if kept != ["A", "B"] or extra != 1:
        raise SystemExit(f"Begriffsgrenze falsch: {kept} {extra}")
    sample_body = [
        "## Kernaussagen",
        "",
        "- Aufwand ist das Volumen und Ergebnis ist die Preisspanne.",
        "",
    ]
    _, similar_added = append_bullets(
        sample_body,
        "Kernaussagen",
        ["Aufwand ist das Volumen, Ergebnis ist die Preisspanne."],
        similar=0.72,
    )
    if similar_added != 0:
        raise SystemExit("ähnlicher Stichpunkt wurde behalten")
    _, different_added = append_bullets(
        sample_body,
        "Kernaussagen",
        ["Eine enge Kerze mit hohem Volumen ist eine Anomalie."],
        similar=0.72,
    )
    if different_added != 1:
        raise SystemExit("anderer Stichpunkt wurde verworfen")
    capped = cap_sections(
        "X",
        {"Kernaussagen": ["eins", "zwei", "drei"]},
        Lauf(max_neue_punkte=2, max_zeichen=360),
    )
    if capped != {"Kernaussagen": ["eins", "zwei"]}:
        raise SystemExit(f"Punktegrenze falsch: {capped}")
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        trading = root / "Trading"
        note = trading / "Notes" / "01" / "Marktstruktur.md"
        fragment = (
            trading
            / "Pilot"
            / "blocks"
            / "book"
            / "book-block-001-p010-p012.md"
        )
        register = trading / "System" / "Automation" / "concept-links.json"
        note.parent.mkdir(parents=True)
        fragment.parent.mkdir(parents=True)
        register.parent.mkdir(parents=True)
        fragment.write_text(
            "# Test Book — Chapter 1 (pages 10–12)\n\n--- page 10 ---\nBeispiel.\n",
            encoding="utf-8",
        )
        profile = fragment.with_name("markets-in-profile-block-001-p001-p020.md")
        profile.write_text(fragment.read_text(encoding="utf-8"), encoding="utf-8")
        _, pages = book_and_pages(profile)
        profile.unlink()
        if pages != f"S. 1{PAGE_DASH}20":
            raise SystemExit(f"Seitenspanne im Buchslug falsch: {pages}")
        _, plain = book_and_pages(fragment)
        if plain != f"S. 10{PAGE_DASH}12":
            raise SystemExit(f"Seitenspanne falsch: {plain}")
        register.write_text(
            json.dumps(
                {
                    "konzepte": [
                        {
                            "begriff": "Marktstruktur",
                            "zieltyp": "wissensnotiz",
                            "primaer": True,
                            "zielpfad": "Trading/Notes/01/Marktstruktur.md",
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        note.write_text(
            "\n".join(
                [
                    "---",
                    "typ: wissen",
                    "status: platzhalter",
                    "aktualisiert: 2026-10-26",
                    "---",
                    "",
                    "# Marktstruktur",
                    "",
                    "> [!info] Platzhalter",
                    "> Diese Notiz ist angelegt, aber noch nicht befüllt. Inhalte werden ausschließlich aus geprüften Quellen ergänzt (siehe `quellen`).",
                    "",
                    "## Kurzdefinition",
                    "",
                    "## Kernaussagen",
                    "",
                    "## Quellen und Fundstellen",
                    "",
                ]
            ),
            encoding="utf-8",
        )
        roots = Roots(
            vault=root,
            trading=trading,
            notes=trading / "Notes",
            blocks=trading / "Pilot" / "blocks",
            register=register,
            ledger=trading / "Pilot" / "data" / "ledger.jsonl",
        )
        lauf = load_lauf({"CURSOR_AGENT": "1"})
        if lauf.app != "cursor" or lauf.zuordnung_modell not in CURSOR_MODELS:
            raise SystemExit(f"modell nicht erlaubt: {lauf}")
        early = write_link_shards(roots, lauf)
        if len(early) != 1:
            raise SystemExit(f"link-shards: {early}")
        early_text = early[0].read_text(encoding="utf-8")
        if f"Strenge: {lauf.strenge}" not in early_text or f"Höchstens {lauf.max_begriffe}" not in early_text:
            raise SystemExit(early_text)
        link_file = root / "link.json"
        add_file = root / "add.json"
        link_file.write_text(
            json.dumps(
                {"fragment": str(fragment), "begriffe": ["Marktstruktur", "GibtEsNicht"]}
            ),
            encoding="utf-8",
        )
        code = cmd_link(roots, load_records(link_file), dry_run=False)
        if code != 1:
            raise SystemExit(f"unbekannter Begriff muss fehlerhaft sein, code={code}")
        open_names = [path.name for _, files in open_books(roots) for path in files]
        if fragment.name not in open_names:
            raise SystemExit("fehlerhafter Lauf hat das Fragment abgehakt")
        linked = note.read_text(encoding="utf-8")
        if "S. 10–12" not in linked or linked.count("S. 10–12") != 2:
            raise SystemExit(linked)
        again = cmd_link(roots, [{"fragment": str(fragment), "begriffe": ["Marktstruktur"]}], dry_run=False)
        if again != 0 or note.read_text(encoding="utf-8").count("[[") != 1:
            raise SystemExit("Quellenzeile wurde doppelt geschrieben")
        if any(path.name == fragment.name for _, files in open_books(roots) for path in files):
            raise SystemExit("abgehaktes Fragment bleibt offen")
        pending = cmd_pending(roots)
        if pending != 0:
            raise SystemExit("pending fehlgeschlagen")
        fill_paths = write_fill_shards(roots)
        if len(fill_paths) != 1:
            raise SystemExit(f"fill-shards: {fill_paths}")
        fill_text = fill_paths[0].read_text(encoding="utf-8")
        if "Marktstruktur" not in fill_text or "fertig" not in fill_text or "Höchstens" not in fill_text:
            raise SystemExit(fill_text)
        link_paths = write_link_shards(roots)
        if link_paths:
            raise SystemExit("abgehaktes Buch darf keine Link-Shards haben")
        add_file.write_text(
            json.dumps(
                {
                    "begriff": "Marktstruktur",
                    "fragment": str(fragment),
                    "sections": {
                        "Kurzdefinition": ["Auktion aus zwei Seiten."],
                        "Kernaussagen": ["Auktion aus zwei Seiten."],
                    },
                }
            ),
            encoding="utf-8",
        )
        if cmd_add(roots, load_records(add_file), dry_run=False) != 0:
            raise SystemExit("add fehlgeschlagen")
        filled = note.read_text(encoding="utf-8")
        if "status: entwurf" not in filled or "Platzhalter" in filled:
            raise SystemExit(filled)
        if filled.count("Auktion aus zwei Seiten.") != 2:
            raise SystemExit("Deduplizierung hat über Abschnitte hinweg gelöscht")
        if cmd_add(roots, load_records(add_file), dry_run=False) != 0:
            raise SystemExit("zweiter add fehlgeschlagen")
        if note.read_text(encoding="utf-8").count("Auktion aus zwei Seiten.") != 2:
            raise SystemExit("Stichpunkt wurde doppelt angehängt")
        correction = {
            "begriff": "Marktstruktur",
            "fragment": str(fragment),
            "fertig": True,
            "sections": {"Kernaussagen": ["Zeitrahmen bestimmen die Spanne."]},
            "korrekturen": [
                {
                    "abschnitt": "Kurzdefinition",
                    "alt": "Auktion aus zwei Seiten.",
                    "neu": "Auktion aus zwei Seiten, über die Zeit verteilt.",
                }
            ],
        }
        if cmd_add(roots, [correction], dry_run=False) != 0:
            raise SystemExit("Korrektur fehlgeschlagen")
        corrected = note.read_text(encoding="utf-8")
        if "- Auktion aus zwei Seiten, über die Zeit verteilt." not in corrected:
            raise SystemExit(corrected)
        if "- Auktion aus zwei Seiten.\n" not in corrected:
            raise SystemExit(corrected)
        locked = note.read_text(encoding="utf-8").replace("status: entwurf", "status: geprüft")
        note.write_text(locked, encoding="utf-8")
        # Der Ledger kennt das Fragment schon. Eine neue Datei darf die geprüfte Notiz nicht anfassen.
        other = fragment.with_name("book-block-002-p013-p014.md")
        other.write_text(fragment.read_text(encoding="utf-8"), encoding="utf-8")
        if cmd_link(roots, [{"fragment": str(other), "begriffe": []}], dry_run=False) != 0:
            raise SystemExit("leere Zuordnung fehlgeschlagen")
        if any(path.name == other.name for _, files in open_books(roots) for path in files):
            raise SystemExit("Fragment ohne Begriff bleibt offen")
        nxt = trading / "Pilot" / "blocks" / "zzz-next" / "zzz-next-block-001-p001-p002.md"
        nxt.parent.mkdir(parents=True)
        nxt.write_text("# Next — Chapter (pages 1–2)\n\n--- page 1 ---\nX.\n", encoding="utf-8")
        opened = open_books(roots)
        if len(opened) != 1 or opened[0][0].name != "zzz-next" or opened[0][1][0] != nxt:
            raise SystemExit(f"nächstes Buch falsch: {[item[0].name for item in opened]}")
        before = note.read_text(encoding="utf-8")
        blocked = cmd_add(
            roots,
            [
                {
                    "begriff": "Marktstruktur",
                    "fragment": str(other),
                    "sections": {"Kernaussagen": ["Darf nicht hinein."]},
                }
            ],
            dry_run=False,
        )
        if blocked != 1 or note.read_text(encoding="utf-8") != before:
            raise SystemExit("geprüfte Notiz wurde verändert")
        empty = cmd_add(
            roots,
            [
                {
                    "begriff": "Marktstruktur",
                    "fragment": str(other),
                    "sections": {},
                }
            ],
            dry_run=False,
        )
        if empty != 1:
            raise SystemExit("leere Ergänzung auf gesperrter Notiz muss fehlerhaft bleiben")
    self_test_pflege()
    print("apply_update self-test ok")
    return 0


def self_test_pflege() -> None:
    """Dubletten zusammenführen, Bestand der leeren Notizen, Suche und Nachtrag."""
    import tempfile

    def note_text(title: str, status: str, sections: dict[str, list[str]]) -> str:
        lines = ["---", "typ: wissen", f"status: {status}", "aktualisiert: 2026-10-26", "---", "", f"# {title}", ""]
        if status == "platzhalter":
            lines += [
                "> [!info] Platzhalter",
                "> Diese Notiz ist angelegt, aber noch nicht befüllt. Inhalte werden ausschließlich aus geprüften Quellen ergänzt (siehe `quellen`).",
                "",
            ]
        for section in (*CONTENT_SECTIONS, "Eigene Erkenntnisse", "Quellen und Fundstellen", "Verwandte Themen"):
            lines += [f"## {section}", "", *[f"- {item}" for item in sections.get(section, [])], ""]
        return "\n".join(lines)

    flat = "Flaches Open Interest ist ein gelbes Licht: der Trend altert, und die besten Gewinne liegen wahrscheinlich dahinter."
    flat_again = "Immer wenn das Open Interest flach wird, blinkt eine gelbe Warnung: der Trend altert, und die besten Gewinne liegen wahrscheinlich hinter ihm."
    percent = "Steigende Volatilität weitet den Kanal, ein Abstand von 8 bis 10 Prozent ist dann nicht ungewöhnlich."
    widen = "Steigende Volatilität weitet den Kanal."
    overbought = "Erreicht der Preis die Overbought-Linie nicht mehr, warnt das vor einer Abwärtswende."
    with tempfile.TemporaryDirectory() as tmp:
        trading = Path(tmp) / "Trading"
        roots = Roots(
            vault=Path(tmp),
            trading=trading,
            notes=trading / "Notes",
            blocks=trading / "Pilot" / "blocks",
            register=trading / "System" / "Automation" / "concept-links.json",
            ledger=trading / "Pilot" / "data" / "ledger.jsonl",
        )
        concepts = {
            "Trendwende": "Trading/Notes/01 - A/Trendwende.md",
            "Allzeithoch": "Trading/Notes/03 - B/Allzeithoch.md",
            "Order Block": "Trading/Notes/08 - C/Order Block.md",
        }
        roots.register.parent.mkdir(parents=True)
        roots.register.write_text(
            json.dumps(
                {
                    "konzepte": [
                        {"begriff": name, "zieltyp": "wissensnotiz", "primaer": True, "zielpfad": rel, "prioritaet": "A"}
                        for name, rel in concepts.items()
                    ]
                }
            ),
            encoding="utf-8",
        )
        for name, rel in concepts.items():
            (roots.vault / rel).parent.mkdir(parents=True)
            filled = {"Kernaussagen": [flat, percent, overbought], "Regeln und Kriterien": [flat_again, widen]}
            (roots.vault / rel).write_text(
                note_text(name, "entwurf", filled) if name == "Trendwende" else note_text(name, "platzhalter", {}),
                encoding="utf-8",
            )
        book = roots.blocks / "book"
        book.mkdir(parents=True)
        hit = book / "book-block-001-p001-p020.md"
        hit.write_text("# Book — pages 1–20\n\nThe index made a new all-time\nhigh in March.\n", encoding="utf-8")
        chapter = book / "book-block-005-p090-p110.md"
        chapter.write_text("# Book — pages 90–110\n\nNothing here.\n", encoding="utf-8")
        lauf = load_lauf({"CURSOR_AGENT": "1"})

        inventory = write_inventory(roots)
        if [row["begriff"] for row in inventory["leer"]] != ["Allzeithoch", "Order Block"]:
            raise SystemExit(f"Bestand leer falsch: {inventory['leer']}")
        if [row["begriff"] for row in inventory["teilweise_leer"]] != ["Trendwende"]:
            raise SystemExit(f"Bestand teilweise leer falsch: {inventory['teilweise_leer']}")

        topics = open_dedup_notes(roots)
        if sorted(topics) != [1] or len(topics[1][0]) != 1:
            raise SystemExit(f"offene Dubletten-Notizen falsch: {topics}")
        shards, rest = write_dedup_shards(roots, lauf, 1, topics[1][0])
        if len(shards) != 1 or rest != 0 or f"n4 [Regeln und Kriterien] {flat_again}" not in shards[0].read_text(encoding="utf-8"):
            raise SystemExit("Dedup-Shard falsch")
        answer = shards[0].with_suffix(".json")
        answer.write_text(
            json.dumps(
                [
                    {"alt": ["n1", "n4"], "neu": flat},
                    {"alt": ["n2", "n5"], "neu": widen},
                    {"alt": ["n3", "n1"], "neu": overbought},
                ]
            ),
            encoding="utf-8",
        )
        if cmd_dedup(roots, answer, dry_run=False, lauf=lauf) != 0:
            raise SystemExit("dedup fehlgeschlagen")
        merged = (roots.vault / concepts["Trendwende"]).read_text(encoding="utf-8")
        if merged.count(flat) != 1 or flat_again in merged:
            raise SystemExit("gleiche Aussage wurde nicht zusammengeführt")
        if percent not in merged or f"- {widen}\n" not in merged:
            raise SystemExit("Zusammenführung hat Zahlen verloren")
        if overbought not in merged:
            raise SystemExit("Kennung wurde in zwei Gruppen benutzt")
        if open_dedup_notes(roots)[1][0]:
            raise SystemExit("geprüfte Notiz bleibt für Dubletten offen")
        if dedup_reject([flat, flat_again], flat + " Das gilt nach Murphy seit 1986 als Faustregel.", lauf) == "":
            raise SystemExit("hinzugefügter Inhalt wurde angenommen")

        such, waiting = write_such_shards(roots, lauf)
        if len(such) != 1 or waiting != 2 or "- Order Block (" not in such[0].read_text(encoding="utf-8"):
            raise SystemExit("Such-Shard falsch")
        found = [
            {"begriff": "Allzeithoch", "suchwoerter": ["all-time high"], "kapitel": [{"buch": "book", "von": 92, "bis": 104}]},
            {"begriff": "Order Block", "suchwoerter": ["order block", "OB"], "kapitel": []},
        ]
        if cmd_kandidaten(roots, found, lauf) != 0:
            raise SystemExit("kandidaten fehlgeschlagen")
        state = load_candidates(roots)
        if state["Allzeithoch"]["fragmente"] != [vault_rel(roots, hit), vault_rel(roots, chapter)]:
            raise SystemExit(f"Kandidaten falsch: {state['Allzeithoch']}")
        if state["Order Block"]["fragmente"]:
            raise SystemExit("Order Block hat Kandidaten")
        if cmd_fund_shards(roots, lauf) != 0:
            raise SystemExit("fund-shards fehlgeschlagen")
        fund = sorted(work_dir(roots).glob("fund-*.md"))
        if len(fund) != 1 or "Suchwörter: Allzeithoch, all-time high" not in fund[0].read_text(encoding="utf-8"):
            raise SystemExit("Fund-Shard falsch")
        late = [
            {
                "begriff": "Allzeithoch",
                "fragment": str(hit),
                "sections": {"Kurzdefinition": ["Ein Allzeithoch ist der höchste je gehandelte Kurs."]},
                "fertig": True,
            },
            {"begriff": "Allzeithoch", "fragment": str(chapter), "sections": {}, "fertig": True},
        ]
        if cmd_add(roots, late, dry_run=False, with_source=True, lauf=lauf) != 0:
            raise SystemExit("nachtrag fehlgeschlagen")
        high = (roots.vault / concepts["Allzeithoch"]).read_text(encoding="utf-8")
        if "status: entwurf" not in high or "Platzhalter" in high or "höchste je gehandelte" not in high:
            raise SystemExit(high)
        if "book-block-001-p001-p020|S. 1–20]]" not in high or "book-block-005" in high:
            raise SystemExit("Quellenzeile des Nachtrags falsch")
        if cmd_fund_shards(roots, lauf) != 0:
            raise SystemExit("Abschluss fehlgeschlagen")
        block = (roots.vault / concepts["Order Block"]).read_text(encoding="utf-8")
        if block.count(NO_SOURCE_PREFIX) != 1 or "status: platzhalter" not in block:
            raise SystemExit(block)
        inventory = write_inventory(roots)
        if inventory["leer"] != [
            {
                "begriff": "Order Block",
                "hauptthema": "08 - C",
                "prioritaet": "A",
                "notiz": concepts["Order Block"],
                "quelle": "keine",
            }
        ]:
            raise SystemExit(f"Bestand nach Nachtrag falsch: {inventory['leer']}")
        if write_such_shards(roots, lauf)[0]:
            raise SystemExit("Begriff ohne Quelle wird erneut gesucht")
        _front, body = split_document(block)
        if any(NO_SOURCE_PREFIX in line or "Platzhalter" in line for line in drop_placeholder(body)):
            raise SystemExit("Hinweis keine Quelle bleibt nach dem Füllen stehen")


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] in {"-h", "--help"}:
        print(__doc__)
        return 0
    command = argv[1]
    dry_run = "--dry-run" in argv
    args = [arg for arg in argv[2:] if arg != "--dry-run"]
    roots = default_roots()
    if command == "self-test":
        return self_test()
    if command == "prepare":
        return cmd_prepare()
    if command == "publish":
        return cmd_publish(" ".join(args))
    if command == "pending":
        return cmd_pending(roots)
    if command == "next":
        return cmd_next(roots)
    if command == "link-shards":
        return cmd_link_shards(roots)
    if command == "fill-shards":
        return cmd_fill_shards(roots)
    if command == "bestand":
        return cmd_bestand(roots)
    if command == "dedup-shards":
        if args and not args[0].isdigit():
            print("Aufruf: apply_update.py dedup-shards [Themennummer]", file=sys.stderr)
            return 2
        return cmd_dedup_shards(roots, int(args[0]) if args else None)
    if command == "such-shards":
        return cmd_such_shards(roots)
    if command == "fund-shards":
        return cmd_fund_shards(roots)
    if command in {"link", "add", "dedup", "kandidaten", "nachtrag"}:
        if len(args) != 1:
            print(f"Aufruf: apply_update.py {command} datei.json", file=sys.stderr)
            return 2
        if command == "dedup":
            return cmd_dedup(roots, Path(args[0]), dry_run=dry_run)
        records = load_records(Path(args[0]))
        if command == "link":
            return cmd_link(roots, records, dry_run=dry_run)
        if command == "kandidaten":
            return cmd_kandidaten(roots, records)
        return cmd_add(roots, records, dry_run=dry_run, with_source=command == "nachtrag")
    print(f"unbekanntes Kommando: {command}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
