# Continuation Prompt — Curriculum SYP 3. Jahrgang

**Stand:** 2026-11-29 (abends) · Plattform-Change **43/52**, Curriculum-Change **24/28**
**Site live:** https://htl-leonding-college.github.io/curriculum-syp3/
**Module:** 38 von 55 Themen ready
**Git:** alles gepusht bis `17b5005` (Output/Outcome/Benefit). Remote `origin`
über SSH (`git@github.com:htl-leonding-college/curriculum-syp3.git`).

> Löst `2026-11-02-englische-begriffe-und-governance-grafik.md` ab (in
> `continuations/archiv/`). Dort stehen die Sprachregel für Module, die
> Governance-Grafik und ältere offene Punkte im Detail.

---

## Nächster Auftrag des Lehrenden

**UML-Einführung (L21 `uml-overview`) und L22 `uml-class-object` schreiben.**
Theorie eher kurz, dafür **viele Beispiele in PlantUML**. Vorgaben stehen in
`openspec/changes/define-syp3-curriculum/design.md`, **D13**:

* L21: Wozu UML; Übersicht aller Diagrammtypen als **PlantUML-WBS**
  (`@startwbs`) nach **UML 2.5**: Structure (Class*, Object*, Component*,
  Deployment*, Package, Composite structure, Profile), Behaviour (Use case*,
  Activity*, State machine*), Interaction (Sequence, Communication, Timing,
  Interaction overview). `*` = in SYP 3 behandelt, C4 als Ergänzung daneben
  (kein UML).
* L22: Klassendiagramm als **Domain Object Model (DOM)** — nur fachliche
  Entitäten, vergleichbar ERD, **keine Operationen**, keine technischen Klassen.
  Notation laut Tabelle in D13: Klasse, Attribut mit Typ, Assoziation mit Name
  und Multiplizität, Komposition, Generalisierung, Assoziationsklasse, Enum;
  Objektdiagramm: `name : Klasse`, Attributwerte, Links. Beispiele:
  Laborgeräte-Ausleihe als Einstieg (Assoziationsklasse „Schüler leiht Gerät
  von/bis"), Stundenplan und Fahrradverleih als Übungen. **Kein Projektthema
  als Beispiel** (Feuerwehr, Musikkapelle, Restaurant, Kino, Fahrschule,
  Winterdienst/Bauernhof).
* Specs: `specs/curriculum/uml-basics/spec.md` (Requirements „Diagrammtypen
  einordnen", „Klassendiagramm als Domain Object Model").
* Heidelberger Folien `assets/UniHeidelberg/UML1.1/` nur für Begriffe und
  Beispiele — sie sind UML 1.1, Notation nach 2.5.
* Danach: Aufgabe 6.7 in `tasks.md` (L23–L25) und 6.3 (L18, D14).

---

## Einstieg und Umgebung

```
/opsx:apply define-syp3-curriculum
```

**Umgebung:** Claude läuft in einer Ubuntu-VM (192.168.1.80), der Lehrende hat
nur SSH-Zugriff. Vorschau: `python3 -m http.server 8000 --bind 0.0.0.0
--directory build/site` läuft im tmux-Fenster `curriculum-syp3:1`; im Browser
`http://192.168.1.80:8000/`, sonst Tunnel `ssh -L 8000:localhost:8000
stuetz@192.168.1.80` und `http://localhost:8000/`. Vorher
`PYTHON=python3 bash local-convert.sh`. Kein `.venv` im Checkout. SVGs zur
Sichtkontrolle mit `cairosvg` in einem Wegwerf-venv im Scratchpad rendern.

**Arbeitsweise mit dem Lehrenden:**

* Fragen immer nummeriert mit Optionen **1a, 1b, 2a …**, Empfehlung markieren.
  Er antwortet kurz („1a, 2b").
* **Aus dem Manz-Buch nichts ins Curriculum**, bevor das Kapitel mit ihm
  besprochen ist. Das Wiki in `assets/manz-wiki/` ist nur Diskussionsgrundlage.
* Commit lokal ist ok, **Push nur nach ausdrücklichem „ja, pushen"/„1a"** für
  genau diese Commits.
* Nach jeder Änderung neu bauen, damit die Vorschau aktuell ist, und die URL
  nennen.

---

## Seit 02.11. erledigt (alles gepusht)

* Pflichtenheft, Projektantrag, Projektauftrag nach Buchgliederung;
  Projektthemen als revealjs-Folien (`site/projektthemen.adoc`).
* **D12–D15** in `design.md`:
  - D12: Folien `01.Vorgehensmodelle.pdf` in L19/L20 (englisch; dekorative
    fremde Bilder nur Moodle). Nachtrag: L19 nutzt das V-Modell-Bild des
    Lehrenden (`v-model-teacher.png`, deutsch, WAS/WIE) und hat einen Abschnitt
    **hybrides Projektmanagement** (V-Modell = Makrosteuerung durch Governance,
    Scrum = Mikrosteuerung) mit eigenem SVG `hybrid-project-management.svg`.
  - D13: UML-Zuschnitt L21–L25 (siehe oben); Deployment bleibt im 3. Jg.
  - D14: L18 Prinzip vs. Werkzeug.
  - D15: **Output / Outcome / Benefit** (PMflex 2.1.3 = Übersetzung von PM²
    Guide 2.1.3; *dis-benefit* aus PRINCE2). Kern in L4; Ziele als Outcome mit
    Benefit in Klammern; Outputs = Anforderungen mit Verweis aufs Ziel; die
    Abnahme (L17) prüft Outputs. *Ergebnisziel* heißt jetzt **result goal**,
    nicht mehr *outcome goal*.
* **Lesson 8:** Pflichtenheft sagt *was* (in welcher Qualität), der Entwurf
  sagt *wie* — keine „how and with what"-Formulierung mehr.
* **Lesson 7:** Governance-Bild in „Governance does not move".
* **Lesson 11:** Diagramme „OpenSpec Workflow" und „OpenSpec – Changes" des
  Lehrenden (`own`), dazu Tabelle Befehl → was er hinterlässt.
* **Startseite:** Mindmap anklickbar (fertige Themen verlinken auf ihr Modul,
  inline-SVG via `opts=inline`).
* Herkunftsklasse **`quoted`** (Zitat mit Quelle) in Check, Tests, README, P11.

---

## Wartet auf den Lehrenden

1. **Quellen von 8 Folienbildern** in `process-scrum` (`taskboard`,
   `burndown-sketch`, `story-card-0001`, `user-story-examples`,
   `acceptance-criteria-table`, `story-card-template`, `credit-card-payment`,
   `product-backlog-granularity`): derzeit `unclear`.
2. **Zwei selbst zugeordnete Quellen bestätigen:** XP-Diagramm „Don Wells,
   extremeprogramming.org"; Sprint Backlog mit Burndown „Henrik Kniberg, Scrum
   and XP from the Trenches".
3. **6. Projektthema:** Winterdienst oder Bauernhof.
4. **Manz-Buch kapitelweise besprechen** (Wiki: Kap. 2, 3, 7, 9).
5. **3IHIF:** GitHub-Accounts per Moodle-Formular
   (`assets/3ihif/moodle-feedback-github.xml`, Import ungetestet), dann Roster
   in classroom50. Schülerdaten nur in `assets/`.

---

## Weiterhin offen (aus früheren Prompts)

* Docker: Übungen/Fragen nicht an die neuen Bilder angepasst; Netzwerk-Abschnitt
  in `docker-basics` ohne Lernziel und Frage; Terminology-Reihenfolge der
  Docker-Module — nur nach Rücksprache
* Drill „Resolve the same conflict in IntelliJ" nie durchgeklickt
* Buchlücken K3–K10 — erst nach der Buchbesprechung
* Mit SYP4: `governance-weighted-scoring`, JDK-Version, Kubernetes-Vertiefung
* `htl-leonding-example/jg03-syp-git-basics`, `setup-tools.sh` auf Hardware,
  `publish.sh --dry-run`, Rechte an `vibe-coding-vs-software-engineering.jpeg`
* Ausführungsrechte: zehn Skripte im Arbeitsbaum 644 statt 755, absichtlich nicht
  committet. Beim Stagen von `tools/*.py` `git -c core.fileMode=false add`

---

## Noch 17 Module

```
L18  sdd-principle-not-tool          (Praxis fertig: review-milestone-2)
L19  process-waterfall    ✓          compose-basics
L20  process-scrum        ✓          compose-multi-service
L21  uml-overview         <- next    compose-networks-dependencies
L22  uml-class-object     <- next    revealjs-presentations
L23  uml-use-case                    ai-result-verification
L24  uml-activity-state              review-milestone-3
L25  uml-architecture                ai-project-integration
L26  assessment-written-and-oral     minikube-basics
L27  — frei —                        minikube-deploy
L28  —                               minikube-services
```

---

## Konventionen und Fallstricke

**Module:** Pflichtabschnitte `Learning outcomes`, `Decisions`, `Pitfalls`,
`Terminology` (Nullaussage statt leer), dazu `Further reading`. Jedes Lernziel
braucht eine Frage mit `covers: lo-N`, `.Answer` + `[%collapsible]`, „Points the
answer must contain:". Übungen mit `kind: drill` oder `kind: project`.
`status: ready` erst nach `python3 tools/check-curriculum.py --as-ready <id>`.
Vorlage: `modules/process-waterfall/` (neu, kompakt).

**Sprache:** Modultext englisch, auch Fachbegriffe; Deutsch in Klammern bei
erster Verwendung; Terminology-Tabelle *Deutsch | English*. Site englisch, IDs
deutsch.

**Bilder:** nach `modules/<id>/images/`, Pfad ohne `images/`. Bildtitel endet
auf `(own)`, `(free: Lizenz, URL)`, `(quoted: Quelle)` oder `(unclear: …)`.
Bilder aus anderen Modulen kopieren, nicht relativ verlinken.

**Diagramme:** PlantUML inline (`[plantuml,name,svg]`) mit dem Style-Block aus
`docker-basics` (Pastellpalette, `skinparam shadowing false`,
`defaultFontName Helvetica`); Diagrammnamen im Fragenkatalog mit `q-`. In
Aktivitätsdiagrammen Stereotyp-Klassen statt `#Farbe:text;`; keine Notizzeile
beginnt mit `=`.

**Assets** (`.gitignore`, nie committen): Manz-Buch und `manz-wiki/`,
`01.Vorgehensmodelle.pdf`, `freeplane/`, `UniHeidelberg/`, Keynote-Notizen,
`3ihif/`, `v-modell.png`, `openspec-*.jpeg` (Kopien liegen in den Modulen).

**Nicht committen:** `chat.adoc` (auch nicht lesen), `.chat.adoc.swp`,
`prompts/`, die Modusänderungen der Skripte.

## Verifikation

```bash
python3 tools/check-curriculum.py      # 55 Themen, 38 ready, 0 Befunde
python3 -m pytest tools/tests -q       # 68 passed
PYTHON=python3 bash local-convert.sh   # exit 0, ~2 min
python3 tools/rights-report.py         # 41 Bilder: own=24, quoted=8, unclear=9 → exit 1 (bekannt)
gh run list --limit 3
```
