"""Stoffkatalog und Begriffsbestimmungen: Lader, Prüfungen, Ausgabe."""

from __future__ import annotations

import copy
import importlib.util

import pytest
import yaml
from conftest import GOOD_INDEX, REPO_ROOT, Repo, topic

from tools.catalogue import load_catalogue, load_glossary


def _script(name: str):
    spec = importlib.util.spec_from_file_location(
        name.replace("-", "_"), REPO_ROOT / "tools" / f"{name}.py"
    )
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


generator = _script("gen-catalogue")
report = _script("link-report")

CATALOGUE = {
    "meta": {"site": "https://example.org/site", "matura": {"edition": "2026", "questions": 2}},
    "areas": [{"id": "delivery", "title": {"en": "Delivery", "de": "Auslieferung"}}],
    "entries": [
        {
            "id": "version-control",
            "area": "delivery",
            "title": {"en": "Version control", "de": "Versionsverwaltung"},
            "terms": ["commit"],
            "topics": ["git-basics"],
            "matura": [1, 2],
        }
    ],
}

GLOSSARY = {
    "terms": [
        {
            "id": "commit",
            "status": "ready",
            "en": {"term": "commit", "definition": "A recorded state."},
            "de": {"term": "Commit", "also": ["Festschreibung"], "definition": "Ein Stand."},
            "source": "own",
        }
    ]
}


class Data:
    """Katalog und Glossar eines Tests; ``save`` schreibt beide Dateien."""

    def __init__(self, repo: Repo) -> None:
        self.repo = repo
        self.catalogue = copy.deepcopy(CATALOGUE)
        self.glossary = copy.deepcopy(GLOSSARY)
        self.topics = [topic("git-basics", status="ready")]

    @property
    def entry(self) -> dict:
        return self.catalogue["entries"][0]

    @property
    def term(self) -> dict:
        return self.glossary["terms"][0]

    def add_entry(self, entry_id: str, **fields) -> dict:
        entry = {
            "id": entry_id,
            "area": "delivery",
            "title": {"en": entry_id.capitalize(), "de": f"{entry_id} (de)"},
            "purpose": "Needed for the test",
            **fields,
        }
        self.catalogue["entries"].append(entry)
        return entry

    def save(self) -> Repo:
        self.repo.write_model(self.topics)
        for name, data in (("catalogue", self.catalogue), ("glossary", self.glossary)):
            (self.repo.root / f"{name}.yaml").write_text(
                yaml.dump(data, Dumper=_NoAliases, sort_keys=False, allow_unicode=True),
                encoding="utf-8",
            )
        return self.repo

    def load(self):
        return load_catalogue(self.save().model())


class _NoAliases(yaml.SafeDumper):
    def ignore_aliases(self, data) -> bool:
        return True


@pytest.fixture
def data(repo: Repo) -> Data:
    return Data(repo)


# --------------------------------------------------------------------------
# Lader
# --------------------------------------------------------------------------
def test_repository_without_catalogue_has_no_findings(repo: Repo) -> None:
    repo.write_model([topic("git-basics")])
    assert repo.run("catalogue", "coverage", "glossary") == []


def test_moved_topic_appears_in_its_new_year(data: Data) -> None:
    entry = data.load().entries[0]
    assert [t.id for t in entry.topics_in("jg3")] == ["git-basics"]
    assert entry.plan("jg4") is None

    moved = topic("git-basics", status="ready", taught_in="jg4", prerequisite_for="jg5")
    del moved["lesson"]
    data.topics = [moved]
    entry = data.load().entries[0]
    assert entry.plan("jg3") is None
    assert entry.plan("jg4").level == "detail"


def test_levels_follow_the_year_unless_stated(data: Data) -> None:
    entry = data.load().entries[0]
    assert (entry.plan("jg3").level, entry.plan("jg5").level) == ("classify", "review")

    data.entry["years"] = {"jg3": {"level": "detail"}}
    assert data.load().entries[0].plan("jg3").level == "detail"


def test_state_follows_the_material(data: Data) -> None:
    assert data.load().entries[0].state == "available"

    data.topics = [topic("git-basics")]
    assert data.load().entries[0].state == "gap"

    link = {"title": "Lab", "url": "https://example.org/lab"}
    data.entry["years"] = {"jg3": {"links": [link]}}
    entry = data.load().entries[0]
    assert entry.state == "partial"
    assert [t.id for t in entry.planned_topics] == ["git-basics"]


def test_declared_year_without_material_is_open(data: Data) -> None:
    data.entry["years"] = {"jg4": {"aim": "More detail"}}
    entry = data.load().entries[0]
    assert entry.open_years == ("jg4",)
    assert entry.state == "partial"


def test_optional_entry_is_not_a_gap(data: Data) -> None:
    data.add_entry("patterns", optional=True, years={"jg4": {}})
    assert data.load().by_id("patterns").state == "optional"


# --------------------------------------------------------------------------
# Prüfung catalogue
# --------------------------------------------------------------------------
def test_complete_catalogue_has_no_findings(data: Data) -> None:
    assert data.save().run("catalogue", "coverage", "glossary") == []


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        ({"id": "Version Control"}, "ohne gültige id"),
        ({"area": "unknown"}, "unbekannter Bereich 'unknown'"),
        ({"topics": ["git-basics", "git-magic"]}, "unbekanntes Thema 'git-magic'"),
        ({"title": {"en": "Version control"}}, "title fehlt: de"),
        ({"text": "An explanation"}, "unbekannte Angabe text"),
        ({"years": {"jg6": {}}}, "unbekannter Jahrgang 'jg6'"),
        ({"years": {"jg3": {"level": "master"}}}, "unbekannte Stufe 'master'"),
        ({"years": {"jg3": {"links": [{"title": "Lab"}]}}}, "braucht title und url"),
        (
            {"years": {"jg3": {"links": [{"title": "Lab", "url": "lab.html"}]}}},
            "keine vollständige Adresse",
        ),
        ({"optional": "maybe"}, "optional ist weder true noch false"),
    ],
)
def test_catalogue_reports(data: Data, change: dict, expected: str) -> None:
    data.entry.update(change)
    assert expected in data.save().messages("catalogue")


def test_catalogue_duplicate_id(data: Data) -> None:
    data.add_entry("version-control")
    assert "id 'version-control' doppelt" in data.save().messages("catalogue")


def test_catalogue_entry_without_question_needs_a_purpose(data: Data) -> None:
    del data.add_entry("patterns")["purpose"]
    assert "'patterns': ohne Maturanummer ist purpose Pflicht" in data.save().messages(
        "catalogue"
    )


@pytest.mark.parametrize(
    ("url", "rejected"),
    [
        ("https://2627-5ahitm.github.io/lecture-notes/", True),
        ("https://github.com/2526-3bhif-syp/lecture-notes", True),
        ("https://quarkus-seminar.github.io/2024-lab-minikube/", False),
        ("https://github.com/quarkus-seminar/2024-lab-minikube", False),
    ],
)
def test_catalogue_rejects_class_organisations(data: Data, url: str, rejected: bool) -> None:
    data.entry["years"] = {"jg3": {"links": [{"title": "Notes", "url": url}]}}
    assert ("Klassen-Organisation" in data.save().messages("catalogue")) is rejected


# --------------------------------------------------------------------------
# Prüfung coverage
# --------------------------------------------------------------------------
def test_coverage_missing_number(data: Data) -> None:
    data.entry["matura"] = [1]
    assert "Maturanummer 2 ist keinem Eintrag zugeordnet" in data.save().messages("coverage")


def test_coverage_accepts_numbers_only_and_does_not_repeat_the_text(data: Data) -> None:
    data.entry["matura"] = [1, 2, "Geheime Frage"]
    messages = data.save().messages("coverage")
    assert "nur Nummern" in messages
    assert "Geheime Frage" not in messages


def test_coverage_number_out_of_range(data: Data) -> None:
    data.entry["matura"] = [1, 2, 3]
    assert "Maturanummer 3 liegt nicht in 1 bis 2" in data.save().messages("coverage")


def test_coverage_topic_without_entry(data: Data) -> None:
    data.topics.append(topic("git-branching", lesson=2))
    data.topics.append(topic("review", lesson=3, prerequisite_for="none"))
    messages = data.save().messages("coverage")
    assert "Thema 'git-branching' ist Voraussetzung für jg4" in messages
    assert "'review'" not in messages


# --------------------------------------------------------------------------
# Prüfung glossary
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("path", "expected"),
    [
        (("de", "definition"), "freigegeben, aber de.definition fehlt"),
        (("en", "term"), "fehlt: en.term"),
        (("source",), "freigegeben, aber source fehlt"),
    ],
)
def test_glossary_released_term_is_complete(data: Data, path: tuple, expected: str) -> None:
    target = data.term
    for key in path[:-1]:
        target = target[key]
    del target[path[-1]]
    assert expected in data.save().messages("glossary")


def test_glossary_draft_may_be_incomplete(data: Data) -> None:
    data.term["status"] = "planned"
    del data.term["source"], data.term["en"]["definition"]
    assert data.save().run("glossary") == []
    assert not load_glossary(data.repo.model()).terms[0].is_ready


def test_glossary_unknown_status(data: Data) -> None:
    data.term["status"] = "approved"
    assert "status 'approved' ist unbekannt" in data.save().messages("glossary")


def test_glossary_name_used_twice(data: Data) -> None:
    second = copy.deepcopy(data.term)
    second["id"] = "snapshot"
    second["en"]["term"] = "snapshot"
    second["de"] = {"term": "festschreibung", "definition": "Ein Stand."}
    data.glossary["terms"].append(second)
    data.entry["terms"].append("snapshot")
    messages = data.save().messages("glossary")
    assert "'festschreibung' (de) steht bei 'commit' und 'snapshot'" in messages


def test_glossary_and_catalogue_name_each_other(data: Data) -> None:
    data.entry["terms"] = ["branch"]
    messages = data.save().messages("glossary")
    assert "unbekannter Begriff 'branch'" in messages
    assert "Begriff 'commit' kommt in keinem Eintrag des Katalogs vor" in messages


def _module(data: Data, header: str, row: str) -> str:
    table = f'[cols="1,1",options="header"]\n|===\n{header}\n\n{row}\n|===\n'
    index = "\n".join(line[4:] for line in GOOD_INDEX.splitlines())
    assert "* commit / Commit" in index
    data.save().write_module("git-basics", index=index.replace("* commit / Commit", table))
    return data.repo.messages("glossary")


@pytest.mark.parametrize(
    ("header", "row"),
    [
        ("|English |Deutsch", "|commit\n|Commit"),
        ("|Deutsch |English", "|Commit\n|commit"),
        ("|English |Deutsch", "|commit |Festschreibung"),
        ("|English |Deutsch", "|*Commit* (in git)\n|Commit, Stand"),
        # Sammelzelle und nicht aufgenommener Begriff werden nicht verglichen.
        ("|English |Deutsch", "|commit, branch\n|Einspielung, Zweig"),
        ("|English |Deutsch", "|branch\n|Zweig"),
    ],
)
def test_glossary_accepts_module_pairs(data: Data, header: str, row: str) -> None:
    assert _module(data, header, row) == ""


@pytest.mark.parametrize(
    ("header", "row"),
    [
        ("|English |Deutsch", "|commit\n|Einspielung"),
        ("|Deutsch |English", "|Einspielung\n|commit (in git)"),
    ],
)
def test_glossary_reports_diverging_module_pairs(data: Data, header: str, row: str) -> None:
    messages = _module(data, header, row)
    assert "Modul 'git-basics' übersetzt 'commit" in messages
    assert "'Einspielung', glossary.yaml nennt Commit, Festschreibung" in messages


# --------------------------------------------------------------------------
# Generator
# --------------------------------------------------------------------------
def _pages(data: Data) -> tuple[str, str]:
    model = data.save().model()
    catalogue, glossary = load_catalogue(model), load_glossary(model)
    return (
        generator.render_catalogue(catalogue, glossary),
        generator.render_glossary(glossary, catalogue),
    )


def test_page_shows_anchor_level_material_and_number(data: Data) -> None:
    page, _ = _pages(data)
    assert "|[[version-control]]*Version control*" in page
    assert "|*Classify and use* +\n• link:modules/git-basics/index.html[Git basics]" in page
    assert "link:glossary.html#commit[commit]" in page
    assert "|2\n|<<version-control,Version control>>" in page
    assert "== Without material" not in page


def test_page_lists_gaps_until_the_module_is_ready(data: Data) -> None:
    data.topics = [topic("git-basics")]
    page, _ = _pages(data)
    assert "Git basics _(planned)_" in page
    gaps = page.split("== Without material")[1]
    assert "<<version-control,Version control>>" in gaps
    assert "Planned: Git basics" in gaps


def test_page_lists_optional_entries_with_their_purpose(data: Data) -> None:
    data.add_entry("patterns", optional=True, years={"jg4": {}}, purpose="Judge results")
    page, _ = _pages(data)
    assert "== Without material" not in page
    assert "* <<patterns,Patterns>> — Judge results" in page.split("== Optional")[1]


def test_page_escapes_cell_separator_and_bracket(data: Data) -> None:
    data.entry["years"] = {
        "jg3": {"aim": "a | b", "links": [{"title": "x [y]", "url": "https://example.org"}]}
    }
    page, _ = _pages(data)
    assert "a \\| b" in page
    assert "link:https://example.org[x [y\\]^]" in page


def test_glossary_page_shows_released_definition(data: Data) -> None:
    _, page = _pages(data)
    assert "[#commit]\n== commit / Commit" in page
    assert "English:: A recorded state." in page
    assert "Deutsch:: Ein Stand.\n+\n_Auch: Festschreibung_" in page
    assert "Source: own wording" in page
    assert "link:catalogue.html#version-control[Version control]" in page


def test_glossary_page_keeps_the_draft_back(data: Data) -> None:
    data.term["status"] = "planned"
    _, page = _pages(data)
    assert "[#commit]" in page and "still open" in page
    assert "A recorded state." not in page and "Ein Stand." not in page


def test_generated_pages_name_their_source(data: Data, tmp_path) -> None:
    root, build = data.save().root, tmp_path / "out"
    args = ["--curriculum", str(root / "curriculum.yaml"), "--build-dir", str(build)]
    assert generator.main(args) == 0
    for name in ("catalogue", "glossary"):
        head = (build / f"{name}.adoc").read_text(encoding="utf-8").splitlines()[0]
        assert head.startswith("// GENERATED") and head.endswith(f"{name}.yaml")


@pytest.mark.parametrize(
    ("lang", "expected"),
    [
        ("de", ("|Stoff |Wo", "|Versionsverwaltung", "Übungen", "Maturakatalog Nr. 1, 2")),
        ("en", ("|Topic |Where", "|Version control", "Exercises", "Matura catalogue no. 1, 2")),
    ],
)
def test_excerpt_uses_full_addresses(data: Data, capsys, lang: str, expected: tuple) -> None:
    curriculum = str(data.save().root / "curriculum.yaml")
    args = ["--curriculum", curriculum, "--entries", "version-control", "--lang", lang]
    assert generator.main(args) == 0
    text = capsys.readouterr().out
    assert all(part in text for part in expected)
    assert "link:https://example.org/site/modules/git-basics/index.html[Git basics^]" in text
    assert "https://example.org/site/glossary.html#commit" in text
    assert "link:modules" not in text


def test_excerpt_stops_at_unknown_entry(data: Data, capsys) -> None:
    curriculum = str(data.save().root / "curriculum.yaml")
    args = ["--curriculum", curriculum, "--entries", "version-control,magic"]
    assert generator.main(args) == 2
    captured = capsys.readouterr()
    assert captured.out == "" and "magic" in captured.err


# --------------------------------------------------------------------------
# Bericht über externe Adressen
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("answer", "expected"),
    [
        ((200, '<h2 id="part">'), "ok"),
        ((200, "<h2>"), "nachsehen (Sprungmarke #part nicht gefunden)"),
        ((403, ""), "nachsehen (403"),
        ((404, ""), "tot (404)"),
        ((0, ""), "tot (nicht erreichbar)"),
    ],
)
def test_link_report_never_blocks(data: Data, capsys, answer: tuple, expected: str) -> None:
    url = "https://example.org/lab#part"
    data.entry["years"] = {"jg3": {"links": [{"title": "Lab", "url": url}]}}
    curriculum = str(data.save().root / "curriculum.yaml")
    asked: list[str] = []

    def answering(address: str) -> tuple[int, str]:
        asked.append(address)
        return answer

    assert report.main(["--curriculum", curriculum], fetcher=answering) == 0
    assert capsys.readouterr().out.startswith(expected)
    assert asked == ["https://example.org/lab"]
