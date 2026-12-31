# Continuation Prompt — Curriculum SYP 3. Jahrgang

**Stand:** 2026-12-18 · Plattform-Change **43/52**, Curriculum-Change **37/42**
**Site live:** https://htl-leonding-college.github.io/curriculum-syp3/
**Module:** 44 von 57 Themen ready
**Git:** gepusht bis einschließlich P26 `review-milestone-3` (D20) und
der Freigabe von 30 Definitionen, auch `687990a` im Repo `fragenkatalog`.
Es fehlen drei Module: `uml-use-case` (L23), `revealjs-presentations` (P24),
`assessment-written-and-oral`. Der Lehrende will damit noch warten (2026-12-18).

> Löst `2026-12-01-ki-tutorials-und-scrum-board.md` ab (in `continuations/archiv/`).
> Dort: Details zu P11–P13, P26 und D17.

---

## Achtung: Praxis-Nummern haben sich erneut verschoben (D18)

Neues Praxisthema `ssh-keys-and-sessions` in **U12**; die Praxis ab U12 rückt um einen
Unterricht nach (nach D17 schon einmal ab U11). Stand jetzt:

| Thema | vor D17 | nach D17 | jetzt (D18) |
|---|---|---|---|
| `scrum-github-projects` | — | P11 | P11 |
| `ssh-keys-and-sessions` | — | — | P12 |
| `ai-tutorial-leocloud` / `-ralph-loop` | 11 / 12 | 12 / 13 | 13 / 14 |
| `review-milestone-1` / `-2` / `-3` | 13 / 18 / 24 | 14 / 19 / 25 | 15 / 20 / 26 |
| Docker / compose | 14–17 / 19–21 | 15–18 / 20–22 | 16–19 / 21–23 |
| `revealjs-presentations` / `ai-result-verification` | 22 / 23 | 23 / 24 | 24 / 25 |
| `ai-tutorial-graph` | 25 | 26 | 27 |
| minikube | 26–28 | 27–29 | 28–30 |

Die **Theorie** ist unverändert. Praxis-Budget 60 UE; die Reservezone U26–U30 ist in
der Praxis voll belegt — bei Ausfällen gibt es dort keinen Puffer mehr.

---

## Am 2026-12-18 erledigt

* **`taught.yaml`** erstmals befüllt: `uml-class-object`, `ai-overview`,
  `ai-tutorial-local`, `gh-actions-pages` (alle mit 2026-12-18, weil der Lehrende kein
  Datum nannte).
* **P12 `ssh-keys-and-sessions`** (ready, D18), Tutorial mit sieben Aufgaben:
  Schlüssel `htl_key` je Zweck, Passwort-Login und `known_hosts`, `ssh-copy-id` und
  `authorized_keys`, Alias in `~/.ssh/config` mit `scp`, GitHub über `id_ed25519` aus
  `setup-identity.sh`, Tunnel `-L`, geänderter Host-Schlüssel. Übungsserver ist ein
  lokaler Container `lscr.io/linuxserver/openssh-server:10.3_p1-r2-ls247` mit
  `DOCKER_MODS=linuxserver/mods:openssh-server-ssh-tunnel` (sonst
  `AllowTcpForwarding no`). Alle Aufgaben und Lösungen auf der VM gegen den Container
  durchgespielt. Die PlantUML-Grafiken aus der Demo des Lehrenden
  (`htl-leonding-college/quarkus-jar-gh-actions-demo`, `create-oravm.adoc`,
  `plantuml/pipeline.puml`) verwendet und korrigiert (Schlüssel liegt in
  `authorized_keys`). In PlantUML `<U+007E>` für die Tilde schreiben — `~` ist dort
  das Escape-Zeichen.
* **`gh-actions-pages`**: Abschnitt „Integration, delivery, deployment", lo-5 mit
  Frage, Diagramm des Lehrenden `images/cicd-pipeline.png` (aus
  `assets/gh-actions-pipeline.png`, vom Lehrenden in Keynote um das lokale
  git-Repository ergänzt). Linie: Doku = Continuous Deployment, Projekt =
  Continuous Delivery bis `ghcr.io`, Ausrollen von Hand.
* **D18** in `design.md`, Requirement „Anmeldung an Servern mit Schlüsseln" im Spec
  `praxis-toolchain`, Abdeckung, Tasks 9.1–9.3 abgehakt.

**Nicht verifiziert:** SSH-Tutorial auf macOS und unter WSL; `ssh -T git@github.com`
mit einem Schüler-Konto. **Keynote läuft auf der VM nicht** — Folien ändert der
Lehrende selbst; Folien als PDF exportiert lassen sich mit `pdftotext`/`pdftocairo`
lesen (Text ist dort in Kurven umgewandelt, also schwer zu ändern).

**CI/CD-Bild:** Der Lehrende hat die Folie am 2026-12-18 korrigiert („push" zwischen
lokalem und entferntem Repository, „code files", „ie" statt „zB") und das PNG ersetzt.
Offen nur noch kosmetisch: „compile" und „build" stehen unter dem Runner-Kasten statt an
den Pfeilen. Die Website der Demo sagt beim Pfeil zur Registry noch „docker pull"
(falsch).

---

### Zweite Sitzung am 2026-12-18

* **`taught.yaml`** nach den Lecture Notes der 3IHIF (https://3ihif.stuetz.info/, Repo
  `2627-3ihif/2627-3ihif-syp-lecture-notes`) befüllt: 22 Themen vom 2026-09-22 bis
  2026-12-15. Bei Nennung an zwei Tagen gilt der spätere. Lesson-Nummern in den Notizen
  beziehen sich auf den Stand von `curriculum.yaml` am jeweiligen Tag.
* **L24 `uml-activity-state`** ready. PlantUML: Start, Ende und Balken über
  `activityBar` und `circle` im Style-Block füllen; `skinparam conditionStyle diamond`,
  bei `repeat while` aber `InsideDiamond`, sonst fehlen die Bedingungen.
* **OpenSpec 2.4.1:** Skills in `.agents/skills`, Links in `.claude/skills`; `/opsx:…`
  heißt jetzt `/openspec-…`. L11, P10 und P14 angepasst, beide Bilder in L11 sind vom
  Lehrenden (Originale in `assets/`); die von Claude gezeichneten SVG gefielen nicht.
  Achtung: `openspec init` installiert ohne `--scope project` global ins Home.

---

### Neuordnung des Gesamtstoffs (Jahrgänge 3 bis 5)

* **Neue Linie:** 3. Jg ordnet Konzepte und Technologien ein und nutzt sie, mit Wert auf
  Begriffsbestimmungen; 4. Jg wiederholt und geht ins Detail. Das Curriculum des 3. Jg
  bleibt 2026/27, wie es ist.
* **Change `build-topic-catalogue`** ist archiviert (`openspec/changes/archive/2026-12-18-…`),
  die Specs stehen in `openspec/specs/curriculum/`: `catalogue.yaml` (33 Einträge,
  Verweise und Maturanummern) und `glossary.yaml` (16 zweisprachige Definitionen) liegen
  neben `curriculum.yaml`; `tools/gen-catalogue.py` erzeugt daraus `catalogue.html`,
  `glossary.html` und mit `--entries` ein Testverzeichnis für eine Klasse. Regeln stehen im
  Kopf der zwei Dateien und in `README.adoc`.
  30 Definitionen sind freigegeben, es gibt keine offenen Entwürfe.
* **Beim Anlegen eines Themas** in `curriculum.yaml` mit `prerequisite_for` ungleich `none`
  die ID auch in einen Eintrag von `catalogue.yaml` aufnehmen, sonst ist die Prüfung rot.
* **Compose (P21–P23)** ready, Zuschnitt K11. Durchgehendes Beispiel ab P22 ist Miniflux
  mit PostgreSQL; alle Befehle und Fehlermeldungen sind ausprobiert. Der Healthcheck
  braucht `pg_isready -h localhost`, sonst meldet er während der Ersteinrichtung zu früh
  „bereit". In `taught.yaml` steht nur
  `compose-basics` (20.10.).
* **minikube (P28–P30)** ready, Zuschnitt K11, Beispiel `traefik/whoami`. Befehle und
  Fehlermeldungen sind mit `kubectl` 1.32.2 auf einem k3s-Testcluster ausprobiert, nicht
  mit minikube selbst (zu wenig Speicher auf der VM): `minikube start`, `stop`,
  `service`, `image load` einmal auf einem Laptop nachspielen. Für den 4. Jg:
  `2024-lab-minikube-pvc` und `demo-quarkus-webapp-postgres-k8s`. `minikube-basics` ist seit
  31.12. nicht mehr in `taught.yaml`: am 01.12. nur kurz erwähnt, erst nach der Lektion
  wieder eintragen.
* **Testverzeichnis der 5AHITM** (`testvorbereitung.adoc`, ITP Lecture Notes, Clone in
  `~/ai-projekte/2627-5ahitm-itp-lecture-notes`) ist veröffentlicht.
* **Später, eigener Change:** 4. Jg Qualitätssicherung, Design Patterns, Architekturen.
  Zur Qualitätssicherung auch Code-Review mit Agenten: `REVIEW.md`, Befunde als Important, Nit
  und Pre-existing, Begrenzung der Review-Runden, Vorfälle als Testfälle für den Reviewer.
  Quelle: https://claude.dev/blog/solving-code-review-at-anthropic/; der Überblick steht seit
  2026-12-29 in `ai-result-verification` (Entscheidung 1a).

---

## Nächster Auftrag

**Durchgenommene Themen markieren** (entschieden 1a, 2a, 3a; umgesetzt in `b02e624`,
erstmals benutzt am 2026-12-18):
Sagt der Lehrende „X und Y durchgemacht“, trägt der Agent die Themen-IDs mit Datum in
`taught.yaml` ein (`<topic-id>: JJJJ-MM-TT`, ohne Datumsangabe das heutige), baut,
committet lokal. Die Site markiert sie unter „Lessons“ mit ✓ und Datum; Prüfung 11 in
`tools/check-curriculum.py` meldet unbekannte IDs und fehlende Daten. Nennt der
Lehrende nur eine Lesson-Nummer, nachfragen: Theorie, Praxis oder beides?

Danach, in dieser Reihenfolge, soweit der Lehrende nichts anderes sagt:

* **7.8** übrige Quellen aus D16 prüfen (Huang et al., Tieu et al., IBM, LangChain,
  DataCamp). Dafür braucht es vom Lehrenden genaue Titel oder Links.
* **UML** L25 `uml-architecture` ready (D13). Offen: L23 `uml-use-case` (6.7, erst auf Zuruf).
* **L18 `sdd-principle-not-tool`** ready (6.3, D14), Vergleich openspec, Spec Kit 1.5, Markdown mit git.
* **`review-milestone-3`** (P26, planned): beim Schreiben das Board einbauen wie in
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
  `http://192.168.1.80:8000/` (tmux-Fenster `preview` in `curriculum-syp3`), URL nennen.
  Läuft er nicht: `tmux new-window -d -t curriculum-syp3 -n preview -c
  ~/ai-projekte/curriculum-syp3 'python3 -m http.server 8000 --bind 0.0.0.0 --directory
  build/site'`. tmux in Tests nur mit eigenem Socket (`tmux -L <name>`).
* Tutorials: Aufgaben („Task 1: …“) mit aufklappbaren `.Hints` und `*Check:*`, Vorbild
  `modules/ai-tutorial-local/index.adoc`. Fakten gegen `--help` und die Doku prüfen,
  Skripte mit Schein-Agenten testen, Links in „Further reading“ auf 200 prüfen.
* Module: Pflichtabschnitte, Frage je Lernziel mit `covers:`, `status: ready` erst nach
  `tools/check-curriculum.py --as-ready <id>`. Englisch, Deutsch nur in Klammern und in
  der Terminology. PlantUML inline mit dem Style-Block, Diagramme vor dem Commit mit
  `cairosvg` (Wegwerf-venv im Scratchpad) ansehen.
* Nicht committen: `chat.adoc` (am 2026-12-18 im Arbeitsbaum als gelöscht markiert —
  nicht vom Agenten, nicht stagen), `.chat.adoc.swp`, `prompts/`, Modusänderungen,
  `assets/` (dort auch `Maturafragen/`, ein Fragenkatalog — nicht ins Repo). `prompts/`
  auch nicht lesen.
* Manz-Buch: nichts daraus ins Curriculum, bevor das Kapitel mit dem Lehrenden
  besprochen ist. Lokales Wiki zur Diskussion: `assets/manz-wiki/` (OCR je Buchseite,
  Kapitelzusammenfassungen für Kap. 2, 3, 7, 9).

## Verifikation

```bash
python3 tools/check-curriculum.py      # 57 Themen, 44 ready, 0 Befunde
python3 -m pytest tools/tests -q       # 71 passed
PYTHON=python3 bash local-convert.sh   # exit 0
python3 tools/rights-report.py         # 43 Bilder: own=26, quoted=8, unclear=9 → exit 1 (bekannt)
gh run list --limit 3
```
