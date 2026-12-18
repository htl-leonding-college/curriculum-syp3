#!/usr/bin/env python3
"""Stoffkatalog und Begriffsbestimmungen als Seiten, Testverzeichnis als Ausschnitt.

    python tools/gen-catalogue.py
        schreibt build/catalogue.adoc und build/glossary.adoc

    python tools/gen-catalogue.py --entries domain-model,specification --lang de
        gibt ein Verzeichnis für die Lecture Notes einer Klasse aus, mit
        vollständigen Adressen, zum Einfügen (K9)
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import generated  # noqa: E402
from tools.catalogue import (  # noqa: E402
    CATALOGUE_FILENAME,
    GLOSSARY_FILENAME,
    LANGUAGES,
    Catalogue,
    Entry,
    Glossary,
    Link,
    load_catalogue,
    load_glossary,
)
from tools.curriculum import DEFAULT_PATH, Topic, load  # noqa: E402

CATALOGUE_OUTPUT = "catalogue.adoc"
GLOSSARY_OUTPUT = "glossary.adoc"

LEVEL_LABEL = {"classify": "Classify and use", "detail": "In detail", "review": "Review"}
YEAR_LABEL = {"jg3": "Year 3", "jg4": "Year 4", "jg5": "Year 5"}

EXCERPT_LABEL = {
    "en": {
        "topic": "Topic", "where": "Where", "matura": "Matura catalogue no.",
        "exercises": "Exercises", "questions": "Questions", "definition": "Definition",
        "nothing": "No material yet",
    },
    "de": {
        "topic": "Stoff", "where": "Wo", "matura": "Maturakatalog Nr.",
        "exercises": "Übungen", "questions": "Fragen", "definition": "Definition",
        "nothing": "Noch kein Material",
    },
}

HEADER = """\
= {title}
:toc: left
:toc-title: Contents
:toclevels: 2
:icons: font

link:index.html[Back to the curriculum]

"""

BREAK = " +\n"


def _cell(text: str) -> str:
    """Ein senkrechter Strich würde sonst eine neue Zelle beginnen."""
    return text.replace("|", "\\|")


def _label(text: str) -> str:
    """Linktext: eine schließende Klammer würde den Verweis beenden."""
    return _cell(text).replace("]", "\\]")


def _external(link: Link) -> str:
    return f"link:{link.url}[{_label(link.title)}^]"


def _numbers(entry: Entry) -> str:
    return ", ".join(str(n) for n in entry.matura)


# --------------------------------------------------------------------------
# Seite: Stoffkatalog
# --------------------------------------------------------------------------
def _topic(topic: Topic) -> str:
    if topic.is_ready:
        return f"link:modules/{topic.id}/index.html[{_label(topic.title)}]"
    return f"{_cell(topic.title)} _(planned)_"


def _year(entry: Entry, year: str) -> str:
    plan = entry.plan(year)
    if plan is None:
        return "—"
    parts = [f"*{LEVEL_LABEL[plan.level]}*"]
    if plan.aim:
        parts.append(_cell(plan.aim))
    parts += [f"• {_topic(t)}" for t in entry.topics_in(year)]
    parts += [f"• {_external(link)}" for link in plan.links]
    return BREAK.join(parts)


def _name(entry: Entry, glossary: Glossary | None) -> str:
    parts = [f"[[{entry.id}]]*{_cell(entry.title['en'])}*"]
    if entry.title["de"] != entry.title["en"]:
        parts.append(f"_{_cell(entry.title['de'])}_")
    if entry.optional:
        parts.append("(optional)")
    terms = [glossary.by_id(t) for t in entry.terms] if glossary else []
    links = [f"link:glossary.html#{t.id}[{_label(t.en.term)}]" for t in terms if t]
    if links:
        parts.append("Terms: " + ", ".join(links))
    if entry.purpose:
        parts.append(f"Purpose: {_cell(entry.purpose)}")
    return BREAK.join(parts)


def _open(entry: Entry) -> str:
    """Was fehlt — abgeleitet, dazu der Hinweis von Hand."""
    parts = []
    if entry.state == "gap" and not entry.planned_topics:
        parts.append("No material yet")
    else:
        parts += [f"{YEAR_LABEL[y]}: no material yet" for y in entry.open_years]
    parts += [f"Planned: {_cell(t.title)}" for t in entry.planned_topics]
    if entry.missing:
        parts.append(f"Missing: {_cell(entry.missing)}")
    return BREAK.join(parts)


def _ref(entry: Entry) -> str:
    return f"<<{entry.id},{_label(entry.title['en'])}>>"


def render_catalogue(catalogue: Catalogue, glossary: Glossary | None) -> str:
    lines = [
        HEADER.format(title="Topic catalogue, years 3 to 5"),
        "This page says where a topic is taught; it does not teach it. Year 3 places a",
        "concept in the project flow and uses it, year 4 repeats it and goes into",
        "detail, year 5 reviews it for the Matura.",
        "",
        f"Matura numbers refer to the student catalogue, edition {catalogue.edition}.",
        "",
    ]
    for area in catalogue.areas:
        entries = [e for e in catalogue.entries if e.area == area.id]
        if not entries:
            continue
        lines += [
            f"== {area.title['en']}",
            "",
            '[cols="3,4,4,2,1",options="header"]',
            "|===",
            "|Topic |Year 3 |Year 4 |Year 5 |Matura",
            "",
        ]
        for entry in entries:
            lines += [
                f"|{_name(entry, glossary)}",
                *(f"|{_year(entry, year)}" for year in YEAR_LABEL),
                f"|{_numbers(entry) or '—'}",
                "",
            ]
        lines += ["|===", ""]

    lines += [
        "== By Matura question",
        "",
        '[cols="1,6",options="header"]',
        "|===",
        "|No. |Topics",
        "",
    ]
    for number in range(1, catalogue.questions + 1):
        refs = ", ".join(_ref(e) for e in catalogue.entries if number in e.matura)
        lines += [f"|{number}", f"|{refs or '—'}", ""]
    lines += ["|===", ""]

    for title, state, intro in (
        ("Without material", "gap", "Nothing finished exists for these topics yet."),
        ("Partly covered", "partial", "Material exists, but not for everything."),
    ):
        entries = [e for e in catalogue.entries if e.state == state]
        if not entries:
            continue
        lines += [
            f"== {title}", "", intro, "",
            '[cols="3,5,1",options="header"]', "|===", "|Topic |Open |Matura", "",
        ]
        for entry in entries:
            lines += [f"|{_ref(entry)}", f"|{_open(entry)}", f"|{_numbers(entry) or '—'}", ""]
        lines += ["|===", ""]

    optional = [e for e in catalogue.entries if e.optional]
    if optional:
        lines += ["== Optional", "", "Taught if time allows.", ""]
        lines += [f"* {_ref(e)} — {e.purpose}" if e.purpose else f"* {_ref(e)}" for e in optional]
        lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Seite: Begriffsbestimmungen
# --------------------------------------------------------------------------
def render_glossary(glossary: Glossary, catalogue: Catalogue | None) -> str:
    lines = [
        HEADER.format(title="Definitions"),
        "One binding definition per term, in English and German. Other pages link here",
        "instead of defining the term again.",
        "",
    ]
    for term in sorted(glossary.terms, key=lambda t: t.en.term.casefold()):
        lines += [f"[#{term.id}]", f"== {term.en.term} / {term.de.term}", ""]
        if term.is_ready:
            for label, wording in (("English", term.en), ("Deutsch", term.de)):
                lines.append(f"{label}:: {wording.definition}")
                if wording.also:
                    also = "Also" if label == "English" else "Auch"
                    lines += ["+", f"_{also}: {', '.join(wording.also)}_"]
            lines.append("")
            if term.note:
                lines += ["[NOTE]", "====", term.note["en"], "", term.note["de"], "====", ""]
            if isinstance(term.source, Link):
                lines += [f"Source: {_external(term.source)}", ""]
            elif term.source:
                lines += ["Source: own wording", ""]
        else:
            # Der Entwurf steht nicht auf der Site, bis er freigegeben ist.
            lines += ["_The definition is still open._", ""]
        entries = catalogue.entries_for_term(term.id) if catalogue else ()
        refs = ", ".join(
            f"link:catalogue.html#{e.id}[{_label(e.title['en'])}]" for e in entries
        )
        if refs:
            lines += [f"Taught in: {refs}", ""]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Testverzeichnis
# --------------------------------------------------------------------------
def render_excerpt(
    catalogue: Catalogue, glossary: Glossary | None, entry_ids: list[str], lang: str
) -> str:
    """Verzeichnis ausgewählter Einträge mit vollständigen Adressen."""
    unknown = [i for i in entry_ids if catalogue.by_id(i) is None]
    if unknown:
        raise ValueError(f"unbekannte Einträge: {', '.join(unknown)}")
    label = EXCERPT_LABEL[lang]
    lines = [
        '[cols="2,3",options="header"]', "|===",
        f"|{label['topic']} |{label['where']}", "",
    ]
    for entry in (catalogue.by_id(i) for i in entry_ids):
        where = []
        for topic in entry.topics:
            if not topic.is_ready:
                continue
            base = f"{catalogue.site}/modules/{topic.id}"
            where.append(
                f"link:{base}/index.html[{_label(topic.title)}^]"
                f" (link:{base}/exercises.html[{label['exercises']}^],"
                f" link:{base}/questions.html[{label['questions']}^])"
            )
        where += [_external(link) for plan in entry.declared.values() for link in plan.links]
        for term_id in entry.terms:
            term = glossary.by_id(term_id) if glossary else None
            if term and term.is_ready:
                name = _label(getattr(term, lang).term)
                where.append(
                    f"{label['definition']}: "
                    f"link:{catalogue.site}/glossary.html#{term.id}[{name}^]"
                )
        if entry.matura:
            where.append(f"{label['matura']} {_numbers(entry)}")
        lines += [
            f"|{_cell(entry.title[lang])}",
            f"|{BREAK.join(where) or label['nothing']}",
            "",
        ]
    lines += ["|===", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--curriculum", type=Path, default=DEFAULT_PATH)
    parser.add_argument("--build-dir", type=Path, default=None)
    parser.add_argument("--entries", help="Kommaliste von Einträgen: Testverzeichnis ausgeben")
    parser.add_argument("--lang", choices=LANGUAGES, default="de", help="Sprache dazu")
    args = parser.parse_args(argv)

    model = load(args.curriculum)
    catalogue, glossary = load_catalogue(model), load_glossary(model)
    if catalogue is None or glossary is None:
        print(f"{CATALOGUE_FILENAME} oder {GLOSSARY_FILENAME} fehlt", file=sys.stderr)
        return 2

    if args.entries is not None:
        wanted = [part.strip() for part in args.entries.split(",") if part.strip()]
        try:
            print(render_excerpt(catalogue, glossary, wanted, args.lang), end="")
        except ValueError as error:
            print(error, file=sys.stderr)
            return 2
        return 0

    for output, body, source in (
        (CATALOGUE_OUTPUT, render_catalogue(catalogue, glossary), CATALOGUE_FILENAME),
        (GLOSSARY_OUTPUT, render_glossary(glossary, catalogue), GLOSSARY_FILENAME),
    ):
        print(generated.write(output, body, build_dir=args.build_dir, source=source))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
