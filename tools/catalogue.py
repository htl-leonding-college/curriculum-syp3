"""Lademodul für catalogue.yaml und glossary.yaml.

Der Stoffkatalog (``catalogue.yaml``) verweist über die Jahrgänge 3 bis 5 auf
Material, das Glossar (``glossary.yaml``) trägt die maßgeblichen Definitionen.
Was ``curriculum.yaml`` schon weiß — Titel, Jahrgang, Bearbeitungsstand —, steht
in keiner der beiden Dateien, sondern wird hier abgeleitet
(openspec/changes/archive/2026-12-18-build-topic-catalogue/design.md — K1, K2, K5, K6).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import yaml

from tools import adoc
from tools.curriculum import (
    LINE_KEY,
    Curriculum,
    CurriculumError,
    Finding,
    Topic,
    _LineLoader,
)

CATALOGUE_FILENAME = "catalogue.yaml"
GLOSSARY_FILENAME = "glossary.yaml"

YEARS = ("jg3", "jg4", "jg5")
#: Regelfall der Stufe je Jahrgang; ``level`` steht nur bei Abweichung.
DEFAULT_LEVEL = {"jg3": "classify", "jg4": "detail", "jg5": "review"}
LEVELS = tuple(DEFAULT_LEVEL.values())
#: Nur hier wird eigenes Material erwartet; der 5. Jahrgang wiederholt.
TEACHING_YEARS = ("jg3", "jg4")
LANGUAGES = ("en", "de")
TERM_STATUS = ("planned", "ready")
OWN_SOURCE = "own"

ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
#: Klassen-Organisationen heißen <schuljahr>-<klasse> und leben ein Jahr (P13).
CLASS_ORG_RE = re.compile(r"^\d{4}-", re.ASCII)

ENTRY_FIELDS = {
    "id", "area", "title", "terms", "topics", "years", "matura", "missing",
    "optional", "purpose",
}
YEAR_FIELDS = {"level", "aim", "links"}
TERM_FIELDS = {"id", "status", "en", "de", "source", "note"}
WORDING_FIELDS = {"term", "also", "definition"}


@dataclass(frozen=True)
class Link:
    title: str
    url: str


@dataclass(frozen=True)
class YearPlan:
    level: str
    aim: str = ""
    links: tuple[Link, ...] = ()


@dataclass(frozen=True)
class Area:
    id: str
    title: dict[str, str]
    line: int


@dataclass(frozen=True)
class Entry:
    id: str
    area: str
    title: dict[str, str]
    line: int
    terms: tuple[str, ...] = ()
    topic_ids: tuple[str, ...] = ()
    #: Aufgelöste Themen; unbekannte IDs fehlen hier und werden gemeldet.
    topics: tuple[Topic, ...] = ()
    declared: dict[str, YearPlan] = field(default_factory=dict)
    matura: tuple[int, ...] = ()
    missing: str = ""
    optional: bool = False
    purpose: str = ""

    def topics_in(self, year: str) -> tuple[Topic, ...]:
        return tuple(t for t in self.topics if t.taught_in == year)

    def plan(self, year: str) -> YearPlan | None:
        """Was im Jahrgang geschieht, oder ``None``, wenn das Thema fehlt.

        Ein Jahrgang gehört dazu, wenn er eingetragen ist, wenn dort ein Thema
        des Curriculums liegt oder — im 5. — wenn die Matura danach fragt.
        """
        if year in self.declared:
            return self.declared[year]
        if self.topics_in(year) or (year == "jg5" and self.matura):
            return YearPlan(level=DEFAULT_LEVEL[year])
        return None

    def has_material(self, year: str | None = None) -> bool:
        years = (year,) if year else YEARS
        return any(
            any(t.is_ready for t in self.topics_in(y))
            or bool(self.declared.get(y) and self.declared[y].links)
            for y in years
        )

    @property
    def open_years(self) -> tuple[str, ...]:
        """Vorgesehene Jahrgänge ohne eigenes Material."""
        return tuple(
            y for y in TEACHING_YEARS if self.plan(y) and not self.has_material(y)
        )

    @property
    def planned_topics(self) -> tuple[Topic, ...]:
        return tuple(t for t in self.topics if not t.is_ready)

    @property
    def state(self) -> str:
        """``available | partial | gap | optional`` — abgeleitet (K5)."""
        if not self.has_material():
            return "optional" if self.optional else "gap"
        if self.missing or self.planned_topics or self.open_years:
            return "partial"
        return "available"


@dataclass
class Catalogue:
    path: Path
    site: str
    edition: str
    questions: int
    areas: tuple[Area, ...]
    entries: tuple[Entry, ...]
    #: Verstöße gegen Aufbau und Verweise; gemeldet von der Prüfung.
    findings: tuple[Finding, ...] = ()
    coverage_findings: tuple[Finding, ...] = ()

    def by_id(self, entry_id: str) -> Entry | None:
        return next((e for e in self.entries if e.id == entry_id), None)

    def entries_for_term(self, term_id: str) -> tuple[Entry, ...]:
        return tuple(e for e in self.entries if term_id in e.terms)


@dataclass(frozen=True)
class Wording:
    term: str = ""
    also: tuple[str, ...] = ()
    definition: str = ""

    @property
    def names(self) -> tuple[str, ...]:
        return tuple(n for n in (self.term, *self.also) if n)


@dataclass(frozen=True)
class Term:
    id: str
    status: str
    en: Wording
    de: Wording
    line: int
    #: ``"own"``, ein :class:`Link` oder ``None``, wenn die Angabe fehlt.
    source: str | Link | None = None
    note: dict[str, str] = field(default_factory=dict)

    @property
    def is_ready(self) -> bool:
        """Vom Lehrenden freigegeben?"""
        return self.status == "ready"


@dataclass
class Glossary:
    path: Path
    terms: tuple[Term, ...]
    findings: tuple[Finding, ...] = ()

    def by_id(self, term_id: str) -> Term | None:
        return next((t for t in self.terms if t.id == term_id), None)


# --------------------------------------------------------------------------
class _Reader:
    """Liest die Teile einer Datei und sammelt Befunde, statt abzubrechen."""

    def __init__(self, path: Path, check: str) -> None:
        self.path = path
        self.check = check
        self.findings: list[Finding] = []

    def report(self, message: str, line: int | None, check: str | None = None) -> None:
        self.findings.append(Finding(check or self.check, message, self.path, line))

    def unknown(self, raw: dict, allowed: set[str], where: str, line: int) -> None:
        extra = sorted(str(k) for k in raw if k != LINE_KEY and k not in allowed)
        if extra:
            self.report(f"{where}: unbekannte Angabe {', '.join(extra)}", line)

    def mapping(self, value: Any, where: str, line: int) -> dict:
        if value is None:
            return {}
        if not isinstance(value, dict):
            self.report(f"{where}: erwartet wird eine Abbildung", line)
            return {}
        return value

    def items(self, value: Any, where: str, line: int) -> list:
        if value is None:
            return []
        if not isinstance(value, list):
            self.report(f"{where}: erwartet wird eine Liste", line)
            return []
        return value

    def bilingual(self, value: Any, where: str, line: int) -> dict[str, str]:
        raw = self.mapping(value, where, line)
        self.unknown(raw, set(LANGUAGES), where, line)
        result = {lang: _text(raw.get(lang)) for lang in LANGUAGES}
        absent = [lang for lang in LANGUAGES if not result[lang]]
        if absent:
            self.report(f"{where} fehlt: {', '.join(absent)}", line)
        return result

    def link(self, value: Any, where: str, line: int) -> Link | None:
        raw = self.mapping(value, where, line)
        line = raw.get(LINE_KEY, line)
        self.unknown(raw, {"title", "url"}, where, line)
        title, url = _text(raw.get("title")), _text(raw.get("url"))
        if not title or not url:
            self.report(f"{where}: Verweis braucht title und url", line)
            return None
        if urlsplit(url).scheme not in ("http", "https"):
            self.report(f"{where}: keine vollständige Adresse: {url}", line)
            return None
        if is_class_org(url):
            self.report(
                f"{where}: Verweis auf eine Klassen-Organisation: {url} — "
                "der Katalog nennt nur dauerhafte Quellen",
                line,
            )
        return Link(title=title, url=url)

    def identifier(self, raw: dict, seen: dict[str, int], what: str, line: int) -> str:
        identifier = _text(raw.get("id"))
        if not ID_RE.match(identifier):
            self.report(f"{what} ohne gültige id: '{identifier}'", line)
        elif identifier in seen:
            self.report(
                f"id '{identifier}' doppelt, zuerst in Zeile {seen[identifier]}", line
            )
        else:
            seen[identifier] = line
        return identifier


def _text(value: Any) -> str:
    return " ".join(str(value).split()) if value is not None else ""


def is_class_org(url: str) -> bool:
    parts = urlsplit(url)
    host = (parts.hostname or "").casefold()
    if host.endswith(".github.io"):
        return bool(CLASS_ORG_RE.match(host))
    if host in ("github.com", "www.github.com"):
        return bool(CLASS_ORG_RE.match(parts.path.lstrip("/")))
    return False


def _read_yaml(path: Path) -> dict:
    data = yaml.load(path.read_text(encoding="utf-8"), Loader=_LineLoader)
    if not isinstance(data, dict):
        raise CurriculumError(f"{path}: erwartet wird eine Abbildung auf oberster Ebene")
    return data


# --------------------------------------------------------------------------
def load_catalogue(model: Curriculum) -> Catalogue | None:
    """Liest ``catalogue.yaml`` neben dem Modell; ohne Datei ``None``."""
    path = model.path.parent / CATALOGUE_FILENAME
    if not path.is_file():
        return None
    data = _read_yaml(path)
    reader = _Reader(path, "catalogue")
    reader.unknown(data, {"meta", "areas", "entries"}, CATALOGUE_FILENAME, 1)

    meta = reader.mapping(data.get("meta"), "meta", 1)
    meta_line = meta.get(LINE_KEY, 1)
    matura = reader.mapping(meta.get("matura"), "meta.matura", meta_line)
    edition, questions = _text(matura.get("edition")), matura.get("questions")
    if not edition:
        reader.report("meta.matura.edition fehlt", meta_line)
    if type(questions) is not int or questions < 1:
        reader.report("meta.matura.questions ist keine positive ganze Zahl", meta_line)
        questions = 0
    site = _text(meta.get("site")).rstrip("/")
    if not site:
        reader.report("meta.site fehlt", meta_line)

    areas: list[Area] = []
    seen_areas: dict[str, int] = {}
    for raw in reader.items(data.get("areas"), "areas", 1):
        raw = reader.mapping(raw, "areas", 1)
        line = raw.get(LINE_KEY, 1)
        area_id = reader.identifier(raw, seen_areas, "Bereich", line)
        reader.unknown(raw, {"id", "title"}, f"Bereich '{area_id}'", line)
        areas.append(
            Area(area_id, reader.bilingual(raw.get("title"), f"Bereich '{area_id}': title", line), line)
        )

    entries: list[Entry] = []
    seen: dict[str, int] = {}
    for raw in reader.items(data.get("entries"), "entries", 1):
        raw = reader.mapping(raw, "entries", 1)
        entries.append(_entry(reader, raw, seen, set(seen_areas), questions, model))

    coverage = [f for f in reader.findings if f.check == "coverage"]
    coverage += _coverage(path, entries, questions, model)
    return Catalogue(
        path=path,
        site=site,
        edition=edition,
        questions=questions,
        areas=tuple(areas),
        entries=tuple(entries),
        findings=tuple(f for f in reader.findings if f.check != "coverage"),
        coverage_findings=tuple(coverage),
    )


def _entry(
    reader: _Reader,
    raw: dict,
    seen: dict[str, int],
    areas: set[str],
    questions: int,
    model: Curriculum,
) -> Entry:
    line = raw.get(LINE_KEY, 1)
    entry_id = reader.identifier(raw, seen, "Eintrag", line)
    where = f"Eintrag '{entry_id}'"
    reader.unknown(raw, ENTRY_FIELDS, where, line)

    area = _text(raw.get("area"))
    if area not in areas:
        reader.report(f"{where}: unbekannter Bereich '{area}'", line)

    topic_ids = tuple(_text(t) for t in reader.items(raw.get("topics"), f"{where}: topics", line))
    topics = []
    for topic_id in topic_ids:
        topic = model.by_id(topic_id)
        if topic is None:
            reader.report(f"{where}: unbekanntes Thema '{topic_id}'", line)
        else:
            topics.append(topic)

    declared: dict[str, YearPlan] = {}
    years = reader.mapping(raw.get("years"), f"{where}: years", line)
    for year, plan in years.items():
        if year == LINE_KEY:
            continue
        here = f"{where}, {year}"
        if year not in YEARS:
            reader.report(f"{where}: unbekannter Jahrgang '{year}'", line)
            continue
        plan = reader.mapping(plan, here, line)
        plan_line = plan.get(LINE_KEY, line)
        reader.unknown(plan, YEAR_FIELDS, here, plan_line)
        level = _text(plan.get("level")) or DEFAULT_LEVEL[year]
        if level not in LEVELS:
            reader.report(
                f"{here}: unbekannte Stufe '{level}', erlaubt sind {' | '.join(LEVELS)}",
                plan_line,
            )
            level = DEFAULT_LEVEL[year]
        links = [
            reader.link(link, here, plan_line)
            for link in reader.items(plan.get("links"), f"{here}: links", plan_line)
        ]
        declared[year] = YearPlan(
            level=level, aim=_text(plan.get("aim")), links=tuple(x for x in links if x)
        )

    numbers: list[int] = []
    for number in reader.items(raw.get("matura"), f"{where}: matura", line):
        if type(number) is not int:
            # Den Wert nicht ausgeben: es könnte der Text einer Frage sein.
            reader.report(
                f"{where}: matura nimmt nur Nummern an, keinen Text", line, "coverage"
            )
        elif not 1 <= number <= questions:
            reader.report(
                f"{where}: Maturanummer {number} liegt nicht in 1 bis {questions}",
                line,
                "coverage",
            )
        elif number not in numbers:
            numbers.append(number)

    optional = raw.get("optional", False)
    if not isinstance(optional, bool):
        reader.report(f"{where}: optional ist weder true noch false", line)
        optional = False
    purpose = _text(raw.get("purpose"))
    if not raw.get("matura") and not purpose:
        reader.report(f"{where}: ohne Maturanummer ist purpose Pflicht", line)

    return Entry(
        id=entry_id,
        area=area,
        title=reader.bilingual(raw.get("title"), f"{where}: title", line),
        line=line,
        terms=tuple(_text(t) for t in reader.items(raw.get("terms"), f"{where}: terms", line)),
        topic_ids=topic_ids,
        topics=tuple(topics),
        declared=declared,
        matura=tuple(sorted(numbers)),
        missing=_text(raw.get("missing")),
        optional=optional,
        purpose=purpose,
    )


def _coverage(
    path: Path, entries: list[Entry], questions: int, model: Curriculum
) -> list[Finding]:
    assigned = {n for e in entries for n in e.matura}
    findings = [
        Finding("coverage", f"Maturanummer {n} ist keinem Eintrag zugeordnet", path, 1)
        for n in range(1, questions + 1)
        if n not in assigned
    ]
    used = {topic_id for e in entries for topic_id in e.topic_ids}
    findings += [
        Finding(
            "coverage",
            f"Thema '{t.id}' ist Voraussetzung für {t.prerequisite_for}, "
            f"kommt in {CATALOGUE_FILENAME} aber nicht vor",
            model.path,
            t.line,
        )
        for t in model.topics
        if t.prerequisite_for != "none" and t.id not in used
    ]
    return findings


# --------------------------------------------------------------------------
def load_glossary(model: Curriculum) -> Glossary | None:
    """Liest ``glossary.yaml`` neben dem Modell; ohne Datei ``None``."""
    path = model.path.parent / GLOSSARY_FILENAME
    if not path.is_file():
        return None
    data = _read_yaml(path)
    reader = _Reader(path, "glossary")
    reader.unknown(data, {"terms"}, GLOSSARY_FILENAME, 1)

    terms: list[Term] = []
    seen: dict[str, int] = {}
    names: dict[tuple[str, str], str] = {}
    for raw in reader.items(data.get("terms"), "terms", 1):
        term = _term(reader, reader.mapping(raw, "terms", 1), seen)
        terms.append(term)
        for lang in LANGUAGES:
            for name in getattr(term, lang).names:
                owner = names.setdefault((lang, normalise(name)), term.id)
                if owner != term.id:
                    reader.report(
                        f"Benennung '{name}' ({lang}) steht bei '{owner}' und '{term.id}'",
                        term.line,
                    )
    return Glossary(path=path, terms=tuple(terms), findings=tuple(reader.findings))


def _term(reader: _Reader, raw: dict, seen: dict[str, int]) -> Term:
    line = raw.get(LINE_KEY, 1)
    term_id = reader.identifier(raw, seen, "Begriff", line)
    where = f"Begriff '{term_id}'"
    reader.unknown(raw, TERM_FIELDS, where, line)

    status = _text(raw.get("status")) or "planned"
    if status not in TERM_STATUS:
        reader.report(
            f"{where}: status '{status}' ist unbekannt, "
            f"erlaubt sind {' | '.join(TERM_STATUS)}",
            line,
        )
        status = "planned"

    wordings: dict[str, Wording] = {}
    for lang in LANGUAGES:
        part = reader.mapping(raw.get(lang), f"{where}, {lang}", line)
        reader.unknown(part, WORDING_FIELDS, f"{where}, {lang}", line)
        wordings[lang] = Wording(
            term=_text(part.get("term")),
            also=tuple(
                _text(x) for x in reader.items(part.get("also"), f"{where}, {lang}: also", line)
            ),
            definition=_text(part.get("definition")),
        )
        if not wordings[lang].term:
            reader.report(f"{where} fehlt: {lang}.term", line)
        if status == "ready" and not wordings[lang].definition:
            reader.report(f"{where} ist freigegeben, aber {lang}.definition fehlt", line)

    source: str | Link | None = None
    if raw.get("source") == OWN_SOURCE:
        source = OWN_SOURCE
    elif raw.get("source") is not None:
        source = reader.link(raw["source"], f"{where}: source", line)
    if status == "ready" and raw.get("source") is None:
        reader.report(f"{where} ist freigegeben, aber source fehlt", line)

    note = {}
    if raw.get("note") is not None:
        note = reader.bilingual(raw["note"], f"{where}: note", line)
    return Term(
        id=term_id,
        status=status,
        en=wordings["en"],
        de=wordings["de"],
        line=line,
        source=source,
        note=note,
    )


def check_terms(catalogue: Catalogue | None, glossary: Glossary | None) -> list[Finding]:
    """Katalog und Glossar verweisen in beide Richtungen aufeinander."""
    findings: list[Finding] = []
    known = {t.id for t in glossary.terms} if glossary else set()
    used: set[str] = set()
    for entry in catalogue.entries if catalogue else ():
        used |= set(entry.terms)
        for term_id in entry.terms:
            if term_id not in known:
                findings.append(
                    Finding(
                        "glossary",
                        f"Eintrag '{entry.id}': unbekannter Begriff '{term_id}'",
                        catalogue.path,
                        entry.line,
                    )
                )
    for term in glossary.terms if glossary else ():
        if term.id not in used:
            findings.append(
                Finding(
                    "glossary",
                    f"Begriff '{term.id}' kommt in keinem Eintrag des Katalogs vor",
                    glossary.path,
                    term.line,
                )
            )
    return findings


# --------------------------------------------------------------------------
# Abgleich mit den Terminologie-Abschnitten der Module (K7)
# --------------------------------------------------------------------------

BRACKETS_RE = re.compile(r"\([^)]*\)")
MARKUP_RE = re.compile(r"[*_`]")
CELL_RE = re.compile(r"(?<!\\)\|")
SEVERAL_RE = re.compile(r"\s*[,;/]\s*")


def normalise(name: str) -> str:
    """Vergleichsform: ohne Klammerzusatz, Formatierung und Großschreibung."""
    return " ".join(MARKUP_RE.sub("", BRACKETS_RE.sub(" ", name)).split()).casefold()


def term_pairs(document: adoc.Document) -> list[tuple[str, str, int]]:
    """Begriffspaare (englisch, deutsch, Zeile) eines Moduls.

    Die Kopfzeile der Tabelle sagt, welche Spalte welche Sprache trägt; in den
    Modulen kommen beide Reihenfolgen vor.
    """
    section = document.section("Terminology")
    if section is None:
        return []
    pairs: list[tuple[str, str, int]] = []
    cells: list[tuple[str, int]] | None = None
    for number, line in enumerate(section.body.splitlines(), start=section.line + 1):
        if line.strip() == "|===":
            if cells is None:
                cells = []
                continue
            pairs += _pairs(cells)
            cells = None
        elif cells is not None:
            head, *rest = CELL_RE.split(line)
            if head.strip() and cells:
                cells[-1] = (f"{cells[-1][0]} {head.strip()}", cells[-1][1])
            cells += [(cell.strip(), number) for cell in rest]
    return pairs


def _pairs(cells: list[tuple[str, int]]) -> list[tuple[str, str, int]]:
    header = [cell.casefold() for cell, _ in cells[:2]]
    if sorted(header) != ["deutsch", "english"]:
        return []
    english_first = header[0] == "english"
    result = []
    for (left, line), (right, _) in zip(cells[2::2], cells[3::2]):
        english, german = (left, right) if english_first else (right, left)
        result.append((english, german, line))
    return result


def check_module_terms(model: Curriculum, glossary: Glossary) -> list[Finding]:
    allowed: dict[str, tuple[Term, set[str]]] = {}
    for term in glossary.terms:
        german = {normalise(name) for name in term.de.names}
        for name in term.en.names:
            allowed[normalise(name)] = (term, german)

    findings: list[Finding] = []
    for topic in model.ready:
        if not topic.index_path.is_file():
            continue
        for english, german, line in term_pairs(adoc.read(topic.index_path)):
            term, names = allowed.get(normalise(english), (None, set()))
            if term is None:
                continue
            given = normalise(german)
            if given in names or names & set(SEVERAL_RE.split(given)):
                continue
            findings.append(
                Finding(
                    "glossary",
                    f"Modul '{topic.id}' übersetzt '{english}' mit '{german}', "
                    f"{GLOSSARY_FILENAME} nennt {', '.join(term.de.names)}",
                    topic.index_path,
                    line,
                )
            )
    return findings
