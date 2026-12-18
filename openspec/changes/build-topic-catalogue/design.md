# Design

## Context

Motivation und Umfang stehen in `proposal.md`, die Anforderungen in
`specs/curriculum/stoffkatalog/spec.md` und `specs/curriculum/begriffsbestimmungen/spec.md`.
Für den Entwurf zählt, was schon da ist:

- `curriculum.yaml` ist die einzige Quelle für Themen, Jahrgang und Bearbeitungsstand (P1).
  Prüfungen und Generatoren lesen sie über `tools/curriculum.py`.
- `taught.yaml` zeigt das Muster für eine zweite Datendatei: eigene Datei, eigener Lader,
  eigene Prüfung, Themen nur über ihre ID.
- 44 Module haben einen Abschnitt `Terminology` mit zusammen rund 390 Begriffspaaren, aber
  **keine Definitionen**. Einige Paare widersprechen einander:

  | Englisch | Übersetzungen in den Modulen |
  |---|---|
  | deployment | Veröffentlichung; Inbetriebnahme |
  | target state | Zielzustand; Sollzustand |
  | traceability | Nachverfolgbarkeit; Nachvollziehbarkeit |
  | scope | Projektumfang; Umfang |

- Die Site ist Englisch (P12), die Matura Deutsch.
- Klassen-Organisationen leben ein Schuljahr (P13), das Curriculum ist klassenunabhängig
  (P10).

## Goals / Non-Goals

**Goals:**

- Keine Angabe steht doppelt: Was `curriculum.yaml` weiß, leitet der Katalog ab.
- Ein neuer Eintrag kostet wenige Zeilen.
- Vergessenes fällt in der Prüfung auf, nicht im Unterricht.

**Non-Goals:**

- Kein Werkzeug, das Maturafragen oder deren Text verarbeitet.
- Keine Änderung an fertigen Modulen, außer ein Begriffspaar widerspricht einer
  freigegebenen Definition.
- Keine Suche und keine Filter; die Suche im Browser genügt für rund 33 Einträge.

## Decisions

### K1 — Zwei Dateien: `catalogue.yaml` und `glossary.yaml`

```
curriculum.yaml          catalogue.yaml              glossary.yaml
 Themen 3. Jg    <--ID--  Einträge            --ID-->  Begriffe
 Titel, Jahrgang,         Stufe, Verweise,             Definition en/de,
 Stand                    Maturanummern                Synonyme, Quelle
       \                       |                           /
        \______________________|__________________________/
                               v
              catalogue.html, glossary.html, Testverzeichnis
```

Der Katalog enthält laut Spec keinen Stoff, eine Definition ist aber Stoff. Beide haben
außerdem einen anderen Lebenslauf: Der Katalog ändert sich mit Material und Maturakatalog,
eine freigegebene Definition möglichst nie.

*Alternative:* alles in einer Datei. Verworfen, weil jede Definition vier mehrzeilige Texte
trägt und die Zuordnungen darin untergehen.

*Alternative:* Definitionen im Modul, das den Begriff einführt. Verworfen, weil Begriffe des
4. und 5. Jahrgangs kein Modul in diesem Repository haben und fertige Module heuer
unverändert bleiben.

### K2 — Aufbau eines Eintrags

```yaml
meta:
  site: https://htl-leonding-college.github.io/curriculum-syp3
  matura:
    edition: "2026"
    questions: 31

areas:
  - id: delivery
    title: {en: Process models and delivery, de: Vorgehensmodelle und Auslieferung}

entries:
  - id: deployment
    area: delivery
    title: {en: Deployment, de: Deployment}
    terms: [deployment]
    topics: [gh-actions-pages, minikube-deploy]
    years:
      jg3: {aim: Deploy an app and place the step in the project flow}
      jg4:
        aim: Kubernetes objects in detail, with a database
        links:
          - title: Lab minikube with persistent storage
            url: https://quarkus-seminar.github.io/2024-lab-minikube-pvc/
    matura: [15, 29]

  - id: design-patterns
    area: modelling
    title: {en: Design patterns, de: Entwurfsmuster}
    years:
      jg4: {aim: Recognise and name common patterns}
    optional: true
    purpose: Describe and judge what AI agents produce
```

- `topics` steht **ohne Jahrgang** am Eintrag. Der Jahrgang kommt aus `taught_in`. Wird ein
  Thema verschoben, wie `governance-weighted-scoring` in den 4. Jahrgang, stimmt der
  Katalog ohne Änderung.
- `years.<jg>.level` ist nur bei Abweichung vom Regelfall nötig: `classify` (3. Jg),
  `detail` (4. Jg), `review` (5. Jg).
- `missing` ist ein kurzer Hinweis von Hand für Teillücken. Fehlt Material ganz, braucht es
  ihn nicht, das wird abgeleitet (K5).
- `purpose` ist Pflicht, wenn `matura` fehlt.

### K3 — Abgrenzung zu SEW

Die Grenze aus der Spec braucht für Zweifelsfälle eine Prüffrage:

> Bliebe das Thema gleich, wenn das Projekt in einer anderen Programmiersprache geschrieben
> wäre?

Ja: SYP/ITP. Nein: SEW.

| Thema | Ergebnis |
|---|---|
| Testarten, Test Doubles, testgetriebene Entwicklung | SYP/ITP |
| Testcontainers: gegen echte Abhängigkeiten testen | SYP/ITP; die Schreibweise in JUnit ist SEW |
| Datenbank in Kubernetes betreiben | SYP/ITP; der Zugriff mit JPA ist SEW |
| Quarkus, JPA, Angular, GraphQL | SEW |

### K4 — Design Patterns und Architekturen als optionale Einträge

Der Lehrende behandelt sie später eventuell, damit die Schüler die Ergebnisse von
KI-Agenten beschreiben und beurteilen können. Daraus folgt der Zuschnitt: erkennen,
benennen, abwägen, nicht auswendig implementieren. `optional: true` hält beide aus der
Liste der Lücken heraus, sie erscheinen gesondert als „optional“.

### K5 — Stand wird abgeleitet

| Anzeige | Bedingung |
|---|---|
| vorhanden | mindestens ein Thema mit `status: ready` oder ein Link, und keine Bedingung für „teilweise“ |
| teilweise | Material vorhanden, aber `missing`, ein Thema noch `planned`, oder der 3. oder 4. Jahrgang ist vorgesehen und hat kein eigenes Material |
| Lücke | weder fertiges Thema noch Link |
| optional | `optional: true` und kein Material |

*Alternative:* Stand von Hand pflegen. Verworfen, weil er bei jedem fertigen Modul
nachgezogen werden müsste und dann veraltet.

### K6 — Aufbau eines Begriffs

```yaml
- id: deployment
  status: planned            # planned | ready, ready = vom Lehrenden freigegeben
  en:
    term: deployment
    definition: ...
  de:
    term: Deployment
    also: [Inbetriebnahme]
    definition: ...
  source: own                # own | {title, url}
```

- `status` verwendet dieselben Werte wie in `curriculum.yaml`. Agenten schreiben Entwürfe
  mit `planned`; **nur der Lehrende setzt auf `ready`** oder sagt es ausdrücklich an.
- Das Glossar wächst mit dem Bedarf. Die rund 340 Begriffe der Module werden nicht auf
  Vorrat definiert.
- **Erste Lieferung**, 16 Begriffe: project, specification, requirement, requirements
  specification (Lastenheft), functional specification (Pflichtenheft), output, outcome,
  acceptance criterion, version control, continuous integration, continuous delivery,
  deployment, container, image, orchestration, AI agent.

### K7 — Abgleich mit den Terminologie-Abschnitten

Verglichen wird nur, wenn die englische Zelle eines Moduls genau einer eingetragenen
Benennung entspricht. Sammelzellen wie „class, attribute, data type“ bleiben außen vor.
Vor dem Vergleich werden Groß- und Kleinschreibung, Formatierung und Klammerzusätze
entfernt. Nennt die deutsche Zelle mehrere Wörter, genügt es, wenn eines davon eingetragen
ist. Ein Konflikt wird gelöst, indem das Wort als Synonym (`also`) eingetragen oder
das Modul berichtigt wird.

### K8 — Prüfungen

Sie kommen als eigene Gruppe in `tools/check-curriculum.py` und blockieren wie die übrigen:

| Prüfung | Inhalt |
|---|---|
| `catalogue` | IDs eindeutig, Themen und Begriffe bekannt, Pflichtangaben, `purpose` ohne `matura`, keine Adresse einer Klassen-Organisation |
| `coverage` | jede Nummer von 1 bis `meta.matura.questions` und jedes Thema mit `prerequisite_for` ungleich `none` kommt vor; nur ganze Zahlen |
| `glossary` | vier Sprachangaben und Quelle bei `ready`, keine doppelte Benennung, Abgleich K7 |

Externe Adressen prüft ein eigener Bericht, der von Hand gestartet wird und nie blockiert.
Manche Server weisen automatische Abfragen ab (die OMG antwortet mit 403); in der Pipeline
wäre das ein roter Lauf ohne Fehler im Repository.

### K9 — Ausgabe

- **`catalogue.html`**: Übersicht je Bereich mit den Spalten Thema, 3., 4. und 5. Jahrgang
  und Matura; darunter das Verzeichnis nach Maturanummer und die Liste der Lücken.
  Sprungmarke ist die ID des Eintrags.
- **`glossary.html`**: alphabetisch nach englischer Benennung, beide Sprachen
  untereinander, Verweis zum Eintrag. Sprungmarke ist die ID des Begriffs.
- Überschriften und `aim` sind Englisch wie die übrige Site; Namen und Definitionen stehen
  in beiden Sprachen.
- **Testverzeichnis**: `python3 tools/gen-catalogue.py --entries domain-model,specification
  --lang de` schreibt AsciiDoc mit vollständigen Adressen auf die Standardausgabe. Verweise
  auf einzelne Abschnitte und auf die eigenen Lecture Notes ergänzt der Lehrende dort.

### K10 — Auflösung der Widersprüche aus dem Proposal

- **Gliederung des Pflichtenhefts:** Maßgeblich ist die Vorlage der Klassen mit dem Kapitel
  „Problemstellung“, weil der Maturakatalog das Zielbild ist. Die sieben Kapitel des
  Schulbuchs bleiben im Modul des 3. Jahrgangs stehen; ein Hinweis am Begriff
  `functional specification` nennt den Unterschied.
- **Datum eines Themas:** Der Katalog trägt kein Datum. `taught.yaml` gilt für die Site, die
  Regel des Quiz bleibt davon unberührt.

### K11 — Zuschnitt von Compose und minikube im 3. Jahrgang

| Thema | Einordnen und nutzen | Kommt in den 4. Jahrgang |
|---|---|---|
| `compose-basics` | wozu eine Beschreibung für mehrere Dienste; starten, stoppen, Logs | Profile, mehrere Dateien |
| `compose-multi-service` | vorhandene Anwendung mit Datenbank starten, Daten behalten | eigene Images im Verbund optimieren |
| `compose-networks-dependencies` | Dienste finden einander über den Namen; Startreihenfolge mit Healthcheck | getrennte Netze, Absicherung |
| `minikube-basics` | wozu Orchestrierung; Cluster starten, Pod ansehen | Aufbau des Clusters |
| `minikube-deploy` | eine App mit einem Deployment betreiben, skalieren | Konfiguration, Probes, Updates |
| `minikube-services` | App über einen Service erreichen | Ingress, persistenter Speicher, Datenbank |

Themen, IDs, Reihenfolge und Umfang in `curriculum.yaml` ändern sich nicht. Geschrieben
werden die Module im Change `define-syp3-curriculum`, zu dem sie gehören.

### K12 — Entwurf der Einträge

Maschinell geprüft am 2026-12-18: 33 Einträge, alle 31 Nummern und alle weiterführenden
Themen kommen vor. Die Zuordnung der Nummern ist fachlich noch vom Lehrenden zu bestätigen.

| Eintrag | Themen im Curriculum | Matura | Stand |
|---|---|---|---|
| **Project management** | | | |
| `project-basics` | `governance-project-basics` | 1 |  |
| `project-organisation` | – | 2, 3 | Lücke |
| `team-and-reporting` | – | 6 | Lücke |
| `project-goals` | `governance-stakeholders-goals` | 4 |  |
| `project-charter` | `governance-project-charter`, `bridge-charter-to-specs` | 5 |  |
| `ideas-and-decisions` | `governance-idea-generation`, `governance-weighted-scoring` (4. Jg) | 7 |  |
| `project-planning` | `governance-milestones`, `governance-estimation-hygiene`, `bridge-progress-and-milestones` | 8, 9 | teilweise |
| `acceptance` | `governance-acceptance` | – |  |
| **Requirements and specification** | | | |
| `requirements-elicitation` | `governance-requirements-elicitation` | 10 |  |
| `specification` | `sdd-why-specs`, `sdd-specs-replace-requirements` | 11, 12 |  |
| `spec-driven-development` | `sdd-openspec-artifacts`, `sdd-change-lifecycle`, `sdd-principle-not-tool` (geplant), `openspec-hands-on` | 11, 31 |  |
| **Modelling and design** | | | |
| `uml-overview` | `uml-overview` | – |  |
| `domain-model` | `uml-class-object` | 11 |  |
| `behaviour-diagrams` | `uml-activity-state` | 13, 17 |  |
| `use-cases` | `uml-use-case` (geplant) | 14 | Lücke |
| `architecture-diagrams` | `uml-architecture` (geplant) | 15 | Lücke |
| `usability` | – | 16 | Lücke |
| `design-patterns` | – | – | optional |
| `software-architectures` | – | – | optional |
| **Quality assurance** | | | |
| `quality-measures` | – | 18 | Lücke |
| `software-testing` | – | 19, 20, 21, 22, 23 | Lücke |
| **Process models and delivery** | | | |
| `process-models` | `process-models-overview`, `process-waterfall` | 24 |  |
| `scrum-and-issues` | `process-scrum`, `scrum-github-projects` | 25, 27 |  |
| `version-control` | `git-basics`, `git-branching`, `git-pull-requests`, `git-conflicts-remotes` | 28 |  |
| `continuous-integration` | `gh-actions-pages` | 26, 29 |  |
| `deployment` | `gh-actions-pages`, `minikube-deploy` (geplant) | 15, 29 |  |
| `devops` | – | 30 | Lücke |
| **Containers** | | | |
| `containers` | `docker-basics`, `docker-images`, `docker-volumes-config`, `docker-multiarch` | – |  |
| `multi-service-applications` | `compose-basics` (geplant), `compose-multi-service` (geplant), `compose-networks-dependencies` (geplant) | – | Lücke |
| `orchestration` | `minikube-basics` (geplant), `minikube-deploy` (geplant), `minikube-services` (geplant) | – | Lücke |
| **AI agents** | | | |
| `ai-agents` | `ai-overview`, `ai-tutorial-local`, `ai-tutorial-leocloud`, `ai-tutorial-ralph-loop`, `ai-tutorial-graph`, `ai-result-verification` (geplant) | 31 |  |
| **Tools** | | | |
| `documentation-as-code` | `asciidoctor-basics`, `revealjs-presentations` (geplant) | – |  |
| `working-environment` | `learning-environment-setup`, `ssh-keys-and-sessions` | – |  |

## Risks / Trade-offs

- **Neue Ausgabe des Maturakatalogs mit anderer Nummerierung** → Die Ausgabe steht in
  `meta.matura.edition`, Einträge hängen nicht an Nummern. Alle Zuordnungen sind dann einmal
  durchzusehen; die Prüfung findet nur fehlende, nicht falsch zugeordnete Nummern.
- **Aus Eintrag und Nummer lässt sich das Thema einer Frage ablesen** → Das ist der Zweck
  der Zuordnung und betrifft nur den Katalog, den die Schüler ohnehin haben. Texte und
  Lösungen kommen nicht ins Repository.
- **„Vorhanden“ heißt nicht „reicht für die Matura“** → `missing` je Eintrag; die
  inhaltliche Durchsicht bleibt Aufgabe des Lehrenden.
- **Entwürfe von Definitionen stehen im öffentlichen Repository** → Auf der Site erscheinen
  sie nicht; im Repository sind sie als `planned` erkennbar.
- **Der Katalog des 3. Jahrgangs trägt Einträge des 4. und 5.** → Es sind nur Verweise.
  Bekommt der 4. Jahrgang ein eigenes Repository (P6), bleibt der Katalog hier und verlinkt
  dorthin.

## Migration Plan

1. Lader, Prüfungen und Tests, danach `catalogue.yaml` mit den Einträgen aus K12.
2. `glossary.yaml` mit der ersten Lieferung als `planned`, Freigabe durch den Lehrenden.
3. Generator, Einbindung in `local-convert.sh` und Verweise auf der Startseite.

Bestehende Seiten und Adressen ändern sich nicht. Zurückgenommen wird der Change, indem die
zwei Dateien, der Generator und die Verweise entfernt werden.
