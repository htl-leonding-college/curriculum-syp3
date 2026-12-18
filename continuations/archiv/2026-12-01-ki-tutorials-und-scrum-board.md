# Continuation Prompt — Curriculum SYP 3. Jahrgang

**Stand:** 2026-12-18 (Inhalt unverändert seit 2026-12-01) · Plattform-Change **43/52**,
Curriculum-Change **34/39**
**Site live:** https://htl-leonding-college.github.io/curriculum-syp3/
**Module:** 42 von 56 Themen ready
**Git:** bis `549c49d` gepusht, Pipeline grün (letzter Lauf 2026-12-05). Dieses
Update ist nur lokal committet — Push erst nach Freigabe.

> Löst `2026-11-29-ki-agenten-d16-und-uml-l21-l22.md` ab (in `continuations/archiv/`).
> Dort: Kern von D16, Form der Tutorials, LeoCloud-Testergebnisse im Detail.

---

## Achtung: Praxis-Nummern haben sich verschoben (D17)

Neues Praxisthema `scrum-github-projects` in **U11**; die Praxis ab U11 rückt um einen
Unterricht nach. Ältere Notizen und D16 nennen noch die alten Nummern:

| Thema | alt | neu |
|---|---|---|
| `scrum-github-projects` | — | P11 |
| `ai-tutorial-leocloud` | L11 | P12 |
| `ai-tutorial-ralph-loop` | L12 | P13 |
| `review-milestone-1` / `-2` / `-3` | 13 / 18 / 24 | 14 / 19 / 25 |
| Docker / compose / revealjs / `ai-result-verification` | 14–17 / 19–21 / 22 / 23 | 15–18 / 20–22 / 23 / 24 |
| `ai-tutorial-graph` | L25 | P26 (Reservezone, Entscheidung 2a: so lassen) |
| minikube | 26–28 | 27–29 |

Die **Theorie** ist unverändert (L18 `sdd-principle-not-tool`, L20 `process-scrum`,
L23–L25 UML …). Praxis-Budget 58 UE, Puffer am Jahresende 6 UE.

---

## Seit 2026-12-01

* **Keine Commits am Inhalt.** Arbeitsbaum sauber bis auf die bekannten Ausnahmen
  (`chat.adoc`, `.chat.adoc.swp`, `prompts/`, Modusänderungen).
* **`taught.yaml` ist noch leer** — es wurde noch kein Thema als durchgenommen
  eingetragen. Beim nächsten Einstieg den Lehrenden fragen, was seit September
  durchgenommen wurde, und mit Datum nachtragen.
* **Vorschau-Server läuft nicht mehr.** Am 2026-12-14 wurden alle tmux-Sitzungen neu
  angelegt (ein Test hatte `tmux kill-server` ausgeführt); `curriculum-syp3` hat nur
  noch Fenster 0. Neu starten:
  `tmux new-window -d -t curriculum-syp3 -n preview -c ~/ai-projekte/curriculum-syp3 'python3 -m http.server 8000 --bind 0.0.0.0 --directory build/site'`.
  tmux in Tests nur mit eigenem Socket (`tmux -L <name>`), siehe globale CLAUDE.md.

## Nächster Auftrag

**Durchgenommene Themen markieren** (entschieden 1a, 2a, 3a; umgesetzt in `b02e624`):
Sagt der Lehrende „X und Y durchgemacht“, trägt der Agent die Themen-IDs mit Datum in
`taught.yaml` ein (`<topic-id>: JJJJ-MM-TT`, ohne Datumsangabe das heutige), baut,
committet lokal. Die Site markiert sie unter „Lessons“ mit ✓ und Datum; Prüfung 11 in
`tools/check-curriculum.py` meldet unbekannte IDs und fehlende Daten. Nennt der
Lehrende nur eine Lesson-Nummer, nachfragen: Theorie, Praxis oder beides?

Danach, in dieser Reihenfolge, soweit der Lehrende nichts anderes sagt:

* **7.8** übrige Quellen aus D16 prüfen (Huang et al., Tieu et al., IBM, LangChain,
  DataCamp). Dafür braucht es vom Lehrenden genaue Titel oder Links.
* **UML** L23 `uml-use-case` (erst auf Zuruf), L24 `uml-activity-state`, L25
  `uml-architecture` (6.7, D13), dann L18 `sdd-principle-not-tool` (6.3, D14).
* **`review-milestone-3`** (P25, planned): beim Schreiben das Board einbauen wie in
  Review 1 und 2 (D17, Nachtrag 1a).

---

## Heute erledigt (2026-11-30 bis 2026-12-01)

* **L9** `ai-tutorial-local`: `tmux detach` (bzw. `! tmux detach` in Claude) als
  Alternative zu Ctrl+b d, weil das am Mac nicht geht.
* **P12 `ai-tutorial-leocloud`** (ready): lokaler Agent baut die Agent-Box (Deployment
  `agent-box`, ubuntu:24.04, `sleep infinity`, PVC `agent-home` als `/root`, Recreate,
  kein Service-Account-Token); Vergleichsmanifest nur in den Hints. Vorbereitung zu
  Hause: LeoCloud-Skill über `llms.txt`, Fine-grained Token für ein Repo. Claude im
  Pod im Yolo-Modus mit `IS_SANDBOX=1`.
* **P13 `ai-tutorial-ralph-loop`** (ready): `ralph/check.sh`, `ralph/PROMPT.md`,
  `ralph/ralph.sh` (Ziel und Abbruch im Skript, eine Task pro Runde), halbe Strecke
  mit Claude, dann `AGENT=agy` (Antigravity CLI statt Gemini CLI). Läuft in der
  Agent-Box über die offenen Tasks eines openspec-Changes.
* **P26 `ai-tutorial-graph`** (ready): `graph/graph.sh` koordiniert (parallel mit
  `&`/`wait` je in eigenem Worktree, Merge bis zum ersten Konflikt, bei rotem Check die
  Ralph-Schleife, Review durch einen Agenten ohne Rechte), PR nach `main` durch den
  Schüler; Merge-Konflikt als Übung.
* **P11 `scrum-github-projects`** (ready, D17): ein Issue je openspec-Change (Tasks
  bleiben in `tasks.md`), Sprints von 2 Wochen als Iteration-Feld, Meilensteine aus
  dem Projektauftrag als GitHub Milestones, Project in der Organisation der Klasse
  (2026/27: `2627-3ihif`); „Done“ = gemergt und archiviert, `Closes #n` schließt das
  Issue. D1 hat einen Nachtrag: Scrum ist wieder der Takt, ohne Story Points.
  Review 1 und 2 zeigen das Board (Kriterium „Way of working“, Burn-up in der Prognose).
  Können Schüler keine Projects anlegen, legt sie der Lehrende an.
* **Übersicht „Project work on GitHub“** (Infografik nach Vorlage des Lehrenden, auf
  Englisch, Entscheidungen 4a/5a) in `scrum-github-projects` unter „What you set up“,
  mit Link zum Ausdrucken. Eigene SVG, erzeugt von
  `modules/scrum-github-projects/images/project-work-github.py` (Text/Layout dort
  ändern, dann `python3 project-work-github.py project-work-github.svg`). Das Skript
  landet mit im Site-Build; bei Bedarf nach `tools/` verschieben.
* D16 mit Nachträgen zu 3a–10a, D17 neu, Spec `vorgehen-sdd` um „Das Projekt läuft in
  Sprints auf einem Board“ ergänzt, `tasks.md` 7.5–7.7 und 8.1–8.3 abgehakt.

**Nicht verifiziert** (dem Lehrenden gesagt):

* Kein echter Lauf im Pod mit `/login`, Token und `/remote-control`.
* Ob `agy` seinen Login im Pod ohne D-Bus-Keyring behält; ob es Yolo als root ablehnt.
* Ralph- und Graph-Skript nur mit Schein-Agenten getestet, nicht mit echten Agenten;
  unklar, ob 4Gi für drei parallele Agenten reichen (Hint: Limit auf 8Gi).
* Kein echtes Project in `2627-3ihif` angelegt; Anleitung nur gegen die
  GitHub-Dokumentation und `gh` 2.46 geprüft. Ein Iteration-Feld lässt sich mit
  `gh project field-create` nicht anlegen (nur im Browser).

---

## Wartet auf den Lehrenden

1. Satz für das LeoCloud-User-Manual, dass eine Agent-Box als Werkzeug erlaubt ist
   (Vorschlag: „Ausgenommen ist eine Agent-Box: ein einzelner Pod mit einem persistenten
   Home, in dem ein KI-Agent an Ihrem Repository arbeitet. Sie ist ein Werkzeug, keine
   Anwendung; sie hat kein Service und keinen Ingress. Was der Agent baut, läuft zuerst
   lokal und auf minikube, bevor es in der LeoCloud eingespielt wird.“). P12 verweist
   darauf.
2. `agy`-Login in einer echten Agent-Box testen.
3. Quellen von 8 Folienbildern in `process-scrum` (derzeit `unclear`); zwei selbst
   zugeordnete Quellen bestätigen (Don Wells; Henrik Kniberg).
4. 6. Projektthema: Winterdienst oder Bauernhof.
5. Manz-Buch kapitelweise besprechen.
6. 3IHIF: GitHub-Accounts per Moodle-Formular, dann Roster in classroom50.

## Weiterhin offen (aus früheren Prompts)

* Docker-Übungen/Fragen an neue Bilder anpassen; Netzwerk-Abschnitt in `docker-basics`
  ohne Lernziel — nur nach Rücksprache
* `openspec validate define-syp3-curriculum` meldet „No deltas found" — schon vor D16,
  wegen der verschachtelten Pfade `specs/curriculum/…`
* Mit SYP4: `governance-weighted-scoring`, JDK-Version (4.2), Kubernetes-Vertiefung (4.1)
* Ausführungsrechte: zehn Skripte im Arbeitsbaum 644 statt 755, absichtlich nicht
  committet; beim Stagen von `tools/*.py` `git -c core.fileMode=false add`

---

## LeoCloud auf dieser VM

* `leocloud` und `kubectl` in `~/.local/bin`, `~/.kube/config` mit dem Token des
  Lehrenden, Kontext `leocloud`, Namespace `student-t-stuetz`.
* Dort laufen `devbox`, `tombox`, `postgres`, `vehicle` — **nicht anfassen**.
* `leocloud auth login` startet der Mensch, nie der Agent (Ablauf im archivierten
  Prompt). Skill und `llms.txt`: https://cloud.htl-leonding.ac.at/llms.txt

---

## Arbeitsweise und Konventionen (Kurzfassung)

* Fragen nummeriert, Optionen **1a, 1b …**, Empfehlung markieren. Konzeptionelles erst
  besprechen, dann umsetzen. Fragen wie „kannst du …?“ sind Diskussion, keine
  Dateiänderung.
* Commit lokal ok, **Push nur nach ausdrücklicher Freigabe** für genau diese Commits.
* Nach jeder Änderung `PYTHON=python3 bash local-convert.sh`, Vorschau
  `http://192.168.1.80:8000/` (tmux-Fenster `preview` in `curriculum-syp3`, bei Bedarf
  neu starten, siehe oben), URL nennen.
* Tutorials: Aufgaben („Task 1: …“) mit aufklappbaren `.Hints` und `*Check:*`, Vorbild
  `modules/ai-tutorial-local/index.adoc`. Fakten gegen `--help` und die Doku prüfen,
  Skripte mit Schein-Agenten testen, Links in „Further reading“ auf 200 prüfen.
* Module: Pflichtabschnitte, Frage je Lernziel mit `covers:`, `status: ready` erst nach
  `tools/check-curriculum.py --as-ready <id>`. Englisch, Deutsch nur in Klammern und in
  der Terminology. PlantUML inline mit dem Style-Block, Diagramme vor dem Commit mit
  `cairosvg` (Wegwerf-venv im Scratchpad) ansehen.
* Nicht committen: `chat.adoc`, `.chat.adoc.swp`, `prompts/`, Modusänderungen,
  `assets/`. `prompts/` auch nicht lesen.
* Manz-Buch: nichts daraus ins Curriculum, bevor das Kapitel mit dem Lehrenden
  besprochen ist. Lokales Wiki zur Diskussion: `assets/manz-wiki/` (OCR je Buchseite,
  Kapitelzusammenfassungen für Kap. 2, 3, 7, 9).

## Verifikation

```bash
python3 tools/check-curriculum.py      # 56 Themen, 42 ready, 0 Befunde
python3 -m pytest tools/tests -q       # 71 passed
PYTHON=python3 bash local-convert.sh   # exit 0
python3 tools/rights-report.py         # 42 Bilder: own=25, quoted=8, unclear=9 → exit 1 (bekannt)
gh run list --limit 3
```
