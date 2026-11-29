# Continuation Prompt — Curriculum SYP 3. Jahrgang

**Stand:** 2026-11-29 · Plattform-Change **42/51**, Curriculum-Change **24/28**
**Site live:** https://htl-leonding-college.github.io/curriculum-syp3/
**Module:** 38 von 55 Themen ready
**Git:** letzter Push `b11d6a2` (UML-Lessons umgestellt), Pipeline grün.
Lokal, **nicht gepusht:** `91c2450` (Module L19/L20) und dieser Prompt.
Remote `origin` über SSH (`git@github.com:htl-leonding-college/curriculum-syp3.git`).

> Löst `2026-11-02-englische-begriffe-und-governance-grafik.md` ab (jetzt in
> `continuations/archiv/`). Dort stehen die Sprachregel für Module, die
> Governance-Grafik und alle älteren offenen Punkte im Detail; was davon noch
> offen ist, steht unten unter „Weiterhin offen".

---

## Einstieg

```
/opsx:apply define-syp3-curriculum
```

Offen sind dort Aufgabe 6.3 (L18) und 6.7 (UML-Module), dazu 4.1/4.2
(Abstimmung mit SYP4). Entscheidungen in
`openspec/changes/define-syp3-curriculum/design.md`, **D12–D14** sind neu.

**Umgebung:** Claude läuft in einer Ubuntu-VM (192.168.1.80), der Lehrende hat
nur SSH-Zugriff. Vorschau: `python3 -m http.server 8000 --bind 0.0.0.0
--directory build/site` läuft im tmux-Fenster `curriculum-syp3:1`; im Browser
`http://192.168.1.80:8000/`, sonst Tunnel `ssh -L 8000:localhost:8000
stuetz@192.168.1.80` und `http://localhost:8000/`. Vorher
`PYTHON=python3 bash local-convert.sh`. Kein `.venv` im Checkout. Zum Rendern
von SVGs zur Sichtkontrolle: `cairosvg` in einem Wegwerf-venv im Scratchpad.

**Arbeitsweise mit dem Lehrenden:**

* Fragen immer nummeriert mit Optionen **1a, 1b, 2a …**, Empfehlung markieren.
  Er antwortet kurz („1a, 2b").
* **Aus dem Manz-Buch nichts ins Curriculum**, bevor das Kapitel mit ihm
  besprochen ist. Das Wiki in `assets/manz-wiki/` ist nur Diskussionsgrundlage.
* Commit lokal ist ok, **Push nur nach ausdrücklichem „ja, pushen"** für genau
  diese Änderung.

---

## Seit 02.11. erledigt

* **Pflichtenheft, Projektantrag, Projektauftrag** nach der Buchgliederung,
  **Projektthemen** als revealjs-Folien (`site/projektthemen.adoc`, sechs Themen:
  Feuerwehr, Musikkapelle, Restaurant, Kino, Fahrschule, Winterdienst;
  Ersatz Bauernhof/Hofladen). `0d0f1ef`, gepusht.
  **Beispiele in Modulen dürfen kein Projektthema vorwegnehmen.**
* **Entscheidungen D12–D14** (`4708a1f`, gepusht):
  - D12: Folien `assets/01.Vorgehensmodelle.pdf` 1:1 in L19/L20, englisch;
    Bilder mit deutschem Text neu zeichnen; fremde Bilder als Zitat
    (`quoted`), dekorative nur in Moodle; Boehm entfällt; XP und User Stories
    in L20.
  - D13: UML L21 Übersicht (WBS nach UML 2.5), L22 Klasse/Objekt als **DOM**
    (nur Entitäten, keine Operationen), L23 Use Case + Vergleich User Story,
    L24 Aktivität + Zustand (nur Grundelemente), L25 Architektur
    (Komponente, Verteilung, C4 Level 1+2). Notationstabelle „behandelt /
    weggelassen" in D13. DOM-Beispiele: Laborgeräte-Ausleihe (Einstieg,
    Assoziationsklasse), Stundenplan, Fahrradverleih. Heidelberger Folien
    (`assets/UniHeidelberg/UML1.1`) nur für Begriffe — sie sind UML 1.1.
  - D14: L18 = Prinzip vs. Werkzeug, Übung „openspec gibt es morgen nicht
    mehr", Überleitung zu L19/L20.
  - Deployment-Diagramm bleibt im 3. Jg (Aufgabe 4.1 betrifft nur noch
    Kubernetes).
* **`curriculum.yaml` umgestellt** (`b11d6a2`, gepusht): `uml-class-object`
  L22, `uml-use-case` L23 (requires `process-scrum`), `uml-activity-state` L24,
  `uml-architecture` L25 (requires `compose-basics`). `coverage.md` nachgezogen,
  dabei zwei veraltete Requirement-Namen korrigiert.
* **Module L19 `process-waterfall` und L20 `process-scrum`** (`91c2450`,
  **lokal**): eigene SVGs (Wasserfall, V-Modell, Scrum-Ablauf, per
  Python-Skript), PlantUML-Mindmap aus `assets/freeplane/demomindmap.mm`,
  WBS für den Detaillierungsgrad, Rasterbilder aus dem PDF mit
  wiederhergestellter Alphamaske.
* **Herkunftsklasse `quoted`** in `tools/adoc.py`, `check-curriculum.py`
  (ohne Quelle → Befund), zwei Tests, README, P11.

---

## Wartet auf den Lehrenden

1. **Quellen von 8 Folienbildern** (Folien 21, 22, 31, 33–37 →
   `taskboard`, `burndown-sketch`, `story-card-0001`, `user-story-examples`,
   `acceptance-criteria-table`, `story-card-template`, `credit-card-payment`,
   `product-backlog-granularity`): derzeit `unclear`. Optionen: Quellen nennen
   → `quoted`; `unclear` lassen; nur Moodle.
2. **Zwei selbst zugeordnete Quellen bestätigen:** XP-Diagramm „Don Wells,
   extremeprogramming.org", Sprint Backlog mit Burndown „Henrik Kniberg, Scrum
   and XP from the Trenches".
3. **Push von `91c2450`** nach Durchsicht in der Vorschau.
4. **6. Projektthema:** Winterdienst oder Bauernhof.
5. **Manz-Buch kapitelweise besprechen** (Wiki: Kap. 2, 3, 7, 9; OCR Kap. 1–9,
   Kap. 10 nur S. 337–341).
6. **3IHIF:** GitHub-Accounts per Moodle-Formular
   (`assets/3ihif/moodle-feedback-github.xml`, Import ungetestet); danach
   Roster in classroom50 und prüfen, ob Einladungen entstehen
   (`GH_TOKEN=$(gh auth token -u htl-leonding) gh api orgs/2627-3ihif/invitations`).
   Schülerdaten nur in `assets/`.

---

## Weiterhin offen (aus früheren Prompts)

* **Mindmap anklickbar** (Wunsch des Lehrenden, 29.11.): Themen in der
  Stoffstruktur-Mindmap verlinken direkt auf ihre Module — Aufgabe 11.1 in
  `setup-curriculum-repository`

* Docker: Übungen/Fragen nicht an die neuen Bilder angepasst; Netzwerk-Abschnitt
  in `docker-basics` ohne Lernziel und Frage; Terminology-Reihenfolge der
  Docker-Module (*English | Deutsch*) — nur nach Rücksprache angleichen
* Drill „Resolve the same conflict in IntelliJ" nie durchgeklickt
* Buchlücken K3–K10 — erst nach der Buchbesprechung
* Mit SYP4: `governance-weighted-scoring`, JDK-Version, Kubernetes-Vertiefung
* `htl-leonding-example/jg03-syp-git-basics`, `setup-tools.sh` auf Hardware,
  `publish.sh --dry-run`, Rechte an `vibe-coding-vs-software-engineering.jpeg`
* Ausführungsrechte: zehn Skripte im Arbeitsbaum 644 statt 755, absichtlich nicht
  committet. Beim Stagen von `tools/*.py` `git -c core.fileMode=false add`
  verwenden, damit die Modusänderung draußen bleibt

---

## Noch 17 Module

```
L18  sdd-principle-not-tool          (Praxis fertig: review-milestone-2)
L19  process-waterfall    ✓          compose-basics
L20  process-scrum        ✓          compose-multi-service
L21  uml-overview                    compose-networks-dependencies
L22  uml-class-object                revealjs-presentations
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

**Sprache:** Modultext englisch, auch Fachbegriffe; Deutsch in Klammern bei
erster Verwendung; deutsche Formularfelder als Paar; Terminology-Tabelle
*Deutsch | English*. Site englisch, IDs deutsch.

**Bilder:** nach `modules/<id>/images/`, Pfad ohne `images/`. Bildtitel endet
auf `(own)`, `(free: Lizenz, URL)`, `(quoted: Quelle)` oder `(unclear: …)`.
Bilder aus anderen Modulen kopieren, nicht relativ verlinken (Slides haben ein
anderes `imagesdir`). Eigene SVGs in der Pastellpalette aus
`templates/module/README.adoc`.

**Diagramme:** PlantUML inline; in Aktivitätsdiagrammen Stereotyp-Klassen statt
`#Farbe:text;`; keine Notizzeile beginnt mit `=`; unruhiges Layout → Graphviz.

**Assets** (`.gitignore`, nie committen): Manz-Buch und `manz-wiki/`,
`01.Vorgehensmodelle.pdf`, `freeplane/`, `UniHeidelberg/`, Keynote-Notizen
(nur eigene Zeichnungen nachzeichnen), `3ihif/`.

**Nicht committen:** `chat.adoc` (auch nicht lesen), `.chat.adoc.swp`,
`prompts/`, die Modusänderungen der Skripte.

**Pipeline:** Job `cancelled` ohne Schritte und ohne `runner_name` ist ein
GitHub-Ausfall — abwarten, dann `gh run rerun <id> --failed`.

## Verifikation

```bash
python3 tools/check-curriculum.py      # 55 Themen, 38 ready, 0 Befunde
python3 -m pytest tools/tests -q       # 67 passed
PYTHON=python3 bash local-convert.sh   # exit 0, ~2 min
python3 tools/rights-report.py         # 37 Bilder: own=20, quoted=8, unclear=9 → exit 1 (bekannt)
gh run list --limit 3
```
