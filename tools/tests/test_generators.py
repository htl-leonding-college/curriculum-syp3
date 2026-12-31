"""Generatoren: eine Änderung im Modell wirkt ohne Handarbeit (P3)."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

from conftest import GOOD_INDEX, GOOD_QUESTIONS, REPO_ROOT, Repo, topic


def _script(name: str):
    spec = importlib.util.spec_from_file_location(
        name.replace("-", "_"), REPO_ROOT / "tools" / f"{name}.py"
    )
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


mindmap = _script("gen-mindmap")
nav = _script("gen-nav")
overview = _script("gen-ue-overview")
questions = _script("gen-questions")


def base(repo: Repo) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1),
        ]
    )


def test_mindmap_contains_new_topic(repo: Repo) -> None:
    base(repo)
    assert "Git basics" in mindmap.render(repo.model())

    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1),
            topic("git-branching", kind="praxis", lesson=2),
        ],
        meta={**repo.model().meta, "budget": {"theorie": 1, "praxis": 4}},
    )
    assert "Git branching" in mindmap.render(repo.model())


def test_mindmap_groups_topics_by_theme(repo: Repo) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1, theme="Git"),
        ]
    )
    lines = mindmap.render(repo.model()).splitlines()
    assert any(line.startswith("***[#") and line.endswith("] Git") for line in lines)
    assert any(line.startswith("****_ ") and "Git basics" in line for line in lines)
    # Ohne theme hängt das Thema eine Ebene höher, direkt unter seinem Block.
    assert any(line.startswith("***_ ") and "Course overview" in line for line in lines)


def test_mindmap_marks_planned_topics(repo: Repo) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1, status="ready"),
            topic("git-basics", kind="praxis", lesson=1),
        ]
    )
    text = mindmap.render(repo.model())
    planned = [line for line in text.splitlines() if "Git basics" in line]
    ready = [line for line in text.splitlines() if "Course overview" in line]
    assert planned and "(planned)" in planned[0] and "<color:" in planned[0]
    assert ready and "(planned)" not in ready[0] and "<color:" not in ready[0]


def test_mindmap_links_ready_topics_only(repo: Repo) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1, status="ready"),
            topic("git-basics", kind="praxis", lesson=1),
        ]
    )
    text = mindmap.render(repo.model())
    ready = [line for line in text.splitlines() if "Course overview" in line]
    planned = [line for line in text.splitlines() if "Git basics" in line]
    assert "[[modules/course-overview/index.html " in ready[0]
    assert "[[" not in planned[0]


def test_nav_links_exercises_and_questions(repo: Repo) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1, status="ready"),
        ]
    )
    text = nav.render(repo.model())
    assert "modules/git-basics/exercises.adoc" in text
    assert "modules/git-basics/questions.adoc" in text
    # Ein geplantes Thema hat keine Lernressource und damit auch keine Verweise.
    assert "course-overview/exercises.adoc" not in text


def _with_later_topic(repo: Repo) -> None:
    moved = topic(
        "weighted-scoring", kind="theorie", taught_in="jg4", prerequisite_for="jg5",
        status="ready",
    )
    del moved["lesson"]
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1),
            moved,
        ]
    )


def test_mindmap_has_one_root_per_year(repo: Repo) -> None:
    _with_later_topic(repo)
    lines = mindmap.render(repo.model()).splitlines()
    roots = [line.split("] ", 1)[1] for line in lines if line.startswith("*[")]
    assert roots == ["SYP3", "SYP4"]
    after_syp4 = lines[[i for i, l in enumerate(lines) if l.endswith("] SYP4")][0]:]
    moved = [line for line in after_syp4 if "Weighted scoring" in line]
    # Ohne Unterrichtsnummer: im nächsten Jahrgang gibt es kein L-Raster dieses Plans.
    assert moved and moved[0].endswith("index.html Weighted scoring]]")


def test_nav_lists_later_topics_after_the_lessons(repo: Repo) -> None:
    _with_later_topic(repo)
    text = nav.render(repo.model())
    assert text.index("* Lesson 1") < text.index("* SYP4") < text.index("Weighted scoring")
    assert "modules/weighted-scoring/index.adoc" in text


def test_overview_names_later_topics_outside_the_budget(repo: Repo) -> None:
    _with_later_topic(repo)
    rendered = overview.render(repo.model())
    assert "== Moved to a later year" in rendered
    assert "* SYP4: Weighted scoring (Theory)" in rendered


def test_mindmap_stays_on_one_side(repo: Repo) -> None:
    base(repo)
    assert "left side" not in mindmap.render(repo.model())


def test_nav_order_follows_lesson(repo: Repo) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1),
            topic("git-branching", kind="praxis", lesson=2),
        ]
    )
    first = nav.render(repo.model())
    assert first.index("Git basics") < first.index("Git branching")

    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=2),
            topic("git-branching", kind="praxis", lesson=1),
        ]
    )
    moved = nav.render(repo.model())
    assert moved.index("Git branching") < moved.index("Git basics")


def test_nav_marks_planned_topics_as_open(repo: Repo) -> None:
    base(repo)
    rendered = nav.render(repo.model())
    assert "_(planned)_" in rendered
    assert "xref:modules/git-basics" not in rendered


def test_nav_links_assignment_template(repo: Repo) -> None:
    entry = topic("git-basics", kind="praxis", lesson=1)
    entry["assignment_template"] = "htl-leonding-example/jg03-syp-git-basics"
    repo.write_model([topic("course-overview", kind="theorie", lesson=1), entry])
    assert "htl-leonding-example/jg03-syp-git-basics[Assignment]" in nav.render(
        repo.model()
    )


def test_overview_sums_change_with_the_model(repo: Repo) -> None:
    base(repo)
    assert "|56" not in overview.render(repo.model())
    rendered = overview.render(repo.model())
    assert "|2\n|2" in rendered.replace("\r", "")  # Praxis: 2 UE, Budget 2


def test_overview_reports_progress(repo: Repo) -> None:
    base(repo)
    assert "0 of 2 topics are finished, 2 are still open." in overview.render(
        repo.model()
    )


def test_questions_carry_tags_from_the_model(repo: Repo, tmp_path: Path) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1, status="ready"),
        ]
    )
    repo.write_module("git-basics", index=GOOD_INDEX, questions=GOOD_QUESTIONS)
    model = repo.model()
    rows = questions.collect(model)
    assert rows and rows[0]["block"] == "werkzeuge"
    assert rows[0]["prerequisite_for"] == "jg4"
    assert rows[0]["covers"] == ["lo-1"]

    rendered = questions.render(model, rows)
    # Die Site zeigt Namen, das Datenattribut fuehrt weiter die ID.
    assert "taught in: year 3" in rendered
    assert 'data-taught_in="jg3"' in rendered
    assert "What does a commit contain?" in rendered


def test_hash_in_question_does_not_pair_with_covers(repo: Repo) -> None:
    """Ein '#12' in der Frage darf die Markierung der Lernziele nicht zerlegen."""
    repo.write_model([topic("git-basics", kind="praxis", lesson=1, status="ready")])
    repo.write_module(
        "git-basics",
        index=GOOD_INDEX,
        questions=GOOD_QUESTIONS.replace(
            "What does a commit contain?", 'What does "Closes #12" do?'
        ),
    )
    model = repo.model()
    rendered = questions.render(model, questions.collect(model))
    # Nur die doppelte Raute gewinnt gegen die einzelne in der Frage.
    assert '. What does "Closes #12" do? [.covers]##(+++<a ' in rendered


def test_covers_link_to_the_learning_outcome(repo: Repo) -> None:
    """Das Kürzel führt ins Modul, der Tooltip zeigt das ganze Lernziel."""
    repo.write_model([topic("git-basics", kind="praxis", lesson=1, status="ready")])
    repo.write_module(
        "git-basics",
        index=GOOD_INDEX.replace(
            "Record a change as a commit",
            'Use `git commit` and say what "done"\n      _really_ means',
        ),
        questions=GOOD_QUESTIONS,
    )
    model = repo.model()
    rendered = questions.render(model, questions.collect(model))
    link = (
        '<a href="../modules/git-basics/index.html#lo-1" '
        'title="Use git commit and say what &quot;done&quot; really means">lo-1</a>'
    )
    # Einmal in der Tabelle, einmal in der Liste.
    assert rendered.count(link) == 2


def test_filter_table_renders_code_and_escapes_html(repo: Repo) -> None:
    """Die Tabelle ist rohes HTML — Backticks und '<' muss der Generator umsetzen."""
    repo.write_model([topic("git-basics", kind="praxis", lesson=1, status="ready")])
    repo.write_module(
        "git-basics",
        index=GOOD_INDEX,
        questions=GOOD_QUESTIONS.replace(
            "What does a commit contain?", "What does `git add <file>` do?"
        ),
    )
    model = repo.model()
    rendered = questions.render(model, questions.collect(model))
    assert "<td>What does <code>git add &lt;file&gt;</code> do?</td>" in rendered


def test_site_output_is_english(repo: Repo, tmp_path: Path) -> None:
    """Die Klasse spricht kein Deutsch — auf der Site darf keins stehen.

    Das Modell fuehrt seine Merkmale weiter deutsch (``theorie``, ``vorgehen``);
    geprueft wird nur, was gerendert wird.
    """
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1, status="ready"),
        ]
    )
    repo.write_module("git-basics", index=GOOD_INDEX, questions=GOOD_QUESTIONS)
    model = repo.model()
    rendered = "\n".join(
        [
            nav.render(model),
            mindmap.render(model),
            overview.render(model),
            questions.render(model, questions.collect(model)),
        ]
    )
    for german in ("Theorie", "Praxis", "Übungen", "Fragen", "(offen)", "Angabe",
                   "Je Art", "Bearbeitungsstand", "Unterricht", "Thema", "Lernziele"):
        assert german not in rendered, f"deutsch auf der Site: {german}"
    assert "Practice: Git basics" in rendered
    assert "Theory: Course overview" in rendered


def test_generated_files_carry_the_marker(repo: Repo, tmp_path: Path) -> None:
    base(repo)
    build = tmp_path / "out"
    mindmap.main(["--curriculum", str(repo.root / "curriculum.yaml"), "--build-dir", str(build)])
    nav.main(["--curriculum", str(repo.root / "curriculum.yaml"), "--build-dir", str(build)])
    overview.main(["--curriculum", str(repo.root / "curriculum.yaml"), "--build-dir", str(build)])
    questions.main(["--curriculum", str(repo.root / "curriculum.yaml"), "--build-dir", str(build)])

    produced = sorted(p.name for p in build.rglob("*") if p.is_file())
    assert produced == ["index.adoc", "nav.adoc", "questions.json", "stoffstruktur.puml", "ue-overview.adoc"]
    for path in build.rglob("*.adoc"):
        assert path.read_text(encoding="utf-8").startswith("// GENERATED")
    assert (build / "stoffstruktur.puml").read_text(encoding="utf-8").startswith("' GENERATED")
    payload = json.loads((build / "questions" / "questions.json").read_text(encoding="utf-8"))
    assert payload["questions"] == []
    assert payload["generated"].startswith("GENERATED")


def test_new_module_skeleton_passes_all_checks(repo: Repo) -> None:
    """Ein frisches Skelett fällt nur inhaltlich auf, nicht strukturell."""
    new_module = _script("new-module")
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1, status="ready"),
        ]
    )
    model = repo.model()
    written = new_module.create(model.by_id("git-basics"))
    assert [p.name for p in written] == ["index.adoc", "exercises.adoc", "questions.adoc"]
    assert repo.run() == []


def test_questions_can_be_selected_by_model_attributes(repo: Repo) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1, status="ready"),
            topic("git-basics", kind="praxis", lesson=1, status="ready", prerequisite_for="jg5"),
        ]
    )
    repo.write_module("git-basics", index=GOOD_INDEX, questions=GOOD_QUESTIONS)
    repo.write_module(
        "course-overview",
        index=GOOD_INDEX.replace("git-basics", "course-overview"),
        questions=GOOD_QUESTIONS.replace("git-basics", "course-overview").replace(
            "What does a commit contain?", "How is the year organised?"
        ),
    )
    rows = questions.collect(repo.model())
    assert len(rows) == 2
    assert [r["topic"] for r in questions.select(rows, prerequisite_for="jg5")] == ["git-basics"]
    assert [r["topic"] for r in questions.select(rows, prerequisite_for="jg4")] == ["course-overview"]
    assert questions.select(rows, block="werkzeuge", kind="praxis")[0]["question"] == (
        "What does a commit contain?"
    )


def test_filter_ui_carries_the_tags_as_data_attributes(repo: Repo) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1, status="ready"),
        ]
    )
    repo.write_module("git-basics", index=GOOD_INDEX, questions=GOOD_QUESTIONS)
    model = repo.model()
    rendered = questions.render(model, questions.collect(model))
    assert 'data-prerequisite_for="jg4"' in rendered
    assert 'data-topic="git-basics"' in rendered
    assert "<select data-field=\"block\">" in rendered


def test_questions_of_planned_modules_stay_out_of_the_catalogue(repo: Repo) -> None:
    repo.write_model(
        [
            topic("course-overview", kind="theorie", lesson=1),
            topic("git-basics", kind="praxis", lesson=1),  # planned
        ]
    )
    repo.write_module("git-basics", index=GOOD_INDEX, questions=GOOD_QUESTIONS)
    assert questions.collect(repo.model()) == []


def test_nav_marks_taught_topics_with_their_date(repo: Repo) -> None:
    base(repo)
    (repo.root / "taught.yaml").write_text("git-basics: 2026-12-01\n", encoding="utf-8")
    lines = nav.render(repo.model()).splitlines()
    marked = [line for line in lines if "✓" in line]
    assert len(marked) == 1
    assert "Git basics" in marked[0] and "2026-12-01" in marked[0]


def test_nav_without_taught_file_marks_nothing(repo: Repo) -> None:
    base(repo)
    assert "✓" not in nav.render(repo.model())
