# Continuation Prompt — Curriculum SYP 3. Jahrgang

**Stand:** 2026-11-29 (nachts) · Plattform-Change **43/52**, Curriculum-Change **28/36**
**Site live:** https://htl-leonding-college.github.io/curriculum-syp3/
**Module:** 38 von 55 Themen ready (L11 und L12 stehen bis zur Neufassung auf planned)
**Git:** gepusht bis `7c38142` (L22 Aggregation). Lokal, **nicht gepusht**:
`38040ce` (D16), `51026fa` (LeoCloud-Test), `6cb3678` (Prompt), `ca5c3ee` (neue IDs),
`aee8c9c` (L8), `d09a634` (L9) und der Commit mit diesem Prompt.

> Löst `2026-11-29-vorgehensmodelle-und-uml-zuschnitt.md` ab (in
> `continuations/archiv/`). Dort: D12–D15, Umgebung, Konventionen im Detail.

---

## Nächster Auftrag

**KI-Agenten-Block nach D16 umbauen** (`design.md`, Abschnitt D16; Spec
`specs/curriculum/praxis-ai/spec.md`; Aufgaben 7.1–7.8 in `tasks.md`).

```
/opsx:apply define-syp3-curriculum
```

Erledigt: 7.1 (neue IDs, Verzeichnisse per `git mv`), 7.2 (LeoCloud-Test), 7.3 L8
`ai-overview`, 7.4 L9 `ai-tutorial-local`. **Offen: 7.5 L11 → 7.6 L12 → 7.7 L25 → 7.8
Quellen prüfen.**

**Zuerst die zwei offenen Fragen an den Lehrenden** (am Ende der letzten Sitzung
gestellt, noch unbeantwortet):

1. Passt L9 in dieser Form? 1a (Empfehlung): ja, L11 genauso. 1b: anpassen.
2. Manifest in L11: 2a (Empfehlung) nur in den Hints als Vergleichslösung, der lokale
   Agent erzeugt es; 2b vollständig im Text, der Agent wendet nur an.

**Form der Tutorials (Entscheidung 2b, 2026-11-29):** keine Schritt-für-Schritt-Rezepte,
sondern Aufgaben („Task 1: …“), die sagen, was danach funktionieren muss; darunter ein
aufklappbarer Block `.Hints` und eine Zeile `*Check:*`. Vorbild ist L9
(`modules/ai-tutorial-local/index.adoc`): Bild „What you set up“, „Before you start“,
vier Tasks, Übersichtstabelle, dann die Pflichtabschnitte. Fakten zu Claude Code gegen
`claude --help` und https://code.claude.com/docs prüfen.

Die neuen IDs: `ai-overview` (L8, ready), `ai-tutorial-local` (L9, ready),
`ai-tutorial-leocloud` (L11, planned), `ai-tutorial-ralph-loop` (L12, planned),
`ai-tutorial-graph` (L25, planned). L11 und L12 enthalten noch den alten Inhalt (mit
Verweisen auf alte IDs) und werden ganz ersetzt.

Kern von D16:

* Zuerst **eine Übersicht** (L8), dann **Tutorials**. Prompting gilt als bekannt, nicht
  zu detailliert werden.
* L8: Fig. 1 „Vibe coding vs. software engineering" bleibt, dann die fünf Stufen
  Prompt → Context → Harness → Loop → Graph engineering. Davor kurz: global vs.
  projektspezifisch (`~/.claude/CLAUDE.md`, `./CLAUDE.md`, `AGENTS.md`), Skills,
  Commands, MCP (nur benennen). Dreaming bei Context engineering, LeoCloud-Skill als
  Harness-Beispiel.
* Continuation-Zyklus **nur als vier Schritte**, Inhalt egal: „create a continuation
  prompt in folder 'continuations'" → „update the continuation prompt" → `/clear`
  (spätestens 25 %) → „read continuations".
* L9 Tutorial lokal: tmux new/detach, `/rename`, Continuation-Zyklus, `/remote-control`.
* L11 Tutorial LeoCloud: lokaler Agent legt Deployment + PVC an, im Pod Claude im
  Yolo-Modus mit `IS_SANDBOX=1`, eigenes Konto (`/login`), Schüler installieren den
  LeoCloud-Skill in ihr Projekt-Repo. Testergebnisse stehen in D16.
* L12 Tutorial Ralph-Loop: dieselbe Schleife mit Claude und Gemini CLI, Abbruchkriterium.
* L25 Tutorial Graph engineering: git-Worktrees hier, nicht beim Ralph-Loop.
* Loop/Graph engineering sind etablierte Begriffe (geprüft: arXiv:2608.21884,
  arXiv:2608.21156); die übrigen Quellen des Lehrenden erst nach Prüfung (7.8).

Danach weiter mit UML: L23 `uml-use-case`, L24, L25 `uml-architecture` (Aufgabe 6.7,
D13) und L18 (6.3, D14). L23 erst auf Zuruf des Lehrenden beginnen.

---

## Heute erledigt

* **L21 `uml-overview`** (ready, gepusht): WBS der 14 UML-2.5-Diagrammtypen, C4 als
  Absatz daneben, „One system, seven views" (Laborgeräte-Ausleihe), Diagramme als
  PlantUML-Quelltext mit Diff.
* **L22 `uml-class-object`** (ready, gepusht): DOM, Vergleich mit ERD, Notation nach
  D13, Assoziationsklasse `Loan`, Gegenbeispiel mit technischen Klassen,
  Objektdiagramm. Nachtrag des Lehrenden: **Komposition vs. Aggregation** (Teil wird
  zerstört bzw. überlebt; Labor ◇ Gerät, Gerät ◆ Zubehör), Übersicht aller sechs
  Beziehungsarten (Realisierung, Abhängigkeit: gezeigt, nicht im DOM), Überschrift
  „Generalisation (inheritance)". D13 nachgetragen.
* **D16** und Spec `praxis-ai` neu, Aufgaben 7.1–7.8.
* **LeoCloud-Test** (7.2 erledigt).
* **L8 `ai-overview`** neu: Fig. 1, Geltungsbereich (Tabelle, Bild `ai-config-scope`),
  Skill/Command/MCP, die fünf Stufen (Bild `ai-five-stages`, Continuation-Zyklus als
  Bild `ai-continuation-cycle`, Memory und Dreaming, Yolo-Modus, Ralph-Loop,
  Worktrees), 6 Fragen, 3 Übungen.
* **L9 `ai-tutorial-local`** neu: tmux, `/rename` + `claude -r <name>`,
  Continuation-Zyklus, `/remote-control` (braucht claude.ai-Abo; Rechner und Prozess
  müssen laufen), Tabelle „What survives what“, 5 Fragen, 3 Übungen.

---

## LeoCloud auf dieser VM

* `leocloud` und `kubectl` liegen in `~/.local/bin` (ohne sudo installiert),
  `~/.kube/config` mit dem Token des Lehrenden, Kontext `leocloud`, Namespace
  `student-t-stuetz`. Abmelden: `leocloud auth logout`.
* Dort laufen `devbox`, `tombox`, `postgres`, `vehicle` — **nicht anfassen**
  (frühere Versuche bzw. Projekte des Lehrenden).
* Login auf der VM: `leocloud auth login --port 42165` starten, die Adresse am Laptop
  öffnen, die Weiterleitung `http://localhost:42165/?…` zurückkopieren und auf der VM
  mit `curl` aufrufen (oder `ssh -L 42165:localhost:42165`). Laut LeoCloud-Skill
  startet den Login der Mensch, nicht der Agent.
* Skill und `llms.txt`: https://cloud.htl-leonding.ac.at/llms.txt; User-Manual:
  https://cloud.htl-leonding.ac.at/html/user-manual.html

---

## Wartet auf den Lehrenden

1. Quellen von 8 Folienbildern in `process-scrum` (derzeit `unclear`).
2. Zwei selbst zugeordnete Quellen bestätigen (Don Wells; Henrik Kniberg).
3. 6. Projektthema: Winterdienst oder Bauernhof.
4. Manz-Buch kapitelweise besprechen.
5. 3IHIF: GitHub-Accounts per Moodle-Formular, dann Roster in classroom50.

## Weiterhin offen (aus früheren Prompts)

* Docker-Übungen/Fragen an neue Bilder anpassen; Netzwerk-Abschnitt in `docker-basics`
  ohne Lernziel — nur nach Rücksprache
* `openspec validate define-syp3-curriculum` meldet „No deltas found" — schon vor D16,
  vermutlich wegen der verschachtelten Pfade `specs/curriculum/…`
* Mit SYP4: `governance-weighted-scoring`, JDK-Version (4.2), Kubernetes-Vertiefung (4.1)
* Ausführungsrechte: zehn Skripte im Arbeitsbaum 644 statt 755, absichtlich nicht
  committet; beim Stagen von `tools/*.py` `git -c core.fileMode=false add`

---

## Arbeitsweise und Konventionen (Kurzfassung)

* Fragen nummeriert, Optionen **1a, 1b …**, Empfehlung markieren. Konzeptionelles erst
  besprechen, dann umsetzen.
* Commit lokal ok, **Push nur nach „ja, pushen"** für genau diese Commits.
* Nach jeder Änderung `PYTHON=python3 bash local-convert.sh`, Vorschau
  `http://192.168.1.80:8000/` (tmux `curriculum-syp3:1`), URL nennen.
* Module: Pflichtabschnitte, Frage je Lernziel mit `covers:`, `status: ready` erst nach
  `tools/check-curriculum.py --as-ready <id>`. Englisch, Deutsch nur in Klammern und in
  der Terminology. PlantUML inline mit dem Style-Block aus `docker-basics`,
  Diagrammnamen in Fragen `q-`, in Übungen `ex-`. Diagramme vor dem Commit mit
  `cairosvg` (Wegwerf-venv im Scratchpad) ansehen.
* Nicht committen: `chat.adoc`, `.chat.adoc.swp`, `prompts/`, Modusänderungen,
  `assets/`.

## Verifikation

```bash
python3 tools/check-curriculum.py      # 55 Themen, 38 ready, 0 Befunde
python3 -m pytest tools/tests -q       # 68 passed
PYTHON=python3 bash local-convert.sh   # exit 0
python3 tools/rights-report.py         # 41 Bilder: own=24, quoted=8, unclear=9 → exit 1 (bekannt)
gh run list --limit 3
```
