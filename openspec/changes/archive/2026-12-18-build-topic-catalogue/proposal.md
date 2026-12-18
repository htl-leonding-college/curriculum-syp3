# Stoffkatalog über die Jahrgänge 3 bis 5

## Why

Das Wissen für SYP/ITP liegt in Quellen, die nicht aufeinander verweisen: Curriculum des
3. Jahrgangs, Fragenkatalog, Maturakatalog, Lecture Notes je Klasse und einzelne Labs.
Niemand kann nachsehen, wo ein Begriff eingeführt, wo er vertieft und wo er geprüft wird.

Gleichzeitig ändert sich der Auftrag der Jahrgänge. Der 3. Jahrgang ordnet Konzepte und
Technologien in den Projektablauf ein und nutzt sie, mit Schwergewicht auf den Begriffen.
Der 4. Jahrgang wiederholt sie und geht ins Detail. Anlass ist jetzt der Test der 5AHITM:
Das Verzeichnis dafür musste von Hand aus mehreren Quellen zusammengesucht werden.

## What Changes

- **Ein Stoffkatalog als dünne Schicht.** Er enthält keine Inhalte, sondern Begriffe und
  Themen mit Verweisen. Je Eintrag steht dort, was in welchem Jahrgang geschieht:

  | Begriff | 3. Jg: einordnen, nutzen | 4. Jg: Details | 5. Jg: Matura |
  |---|---|---|---|
  | Deployment | eine App deployen | Objekte in Kubernetes | Nr. 15, 29 |
  | Specification | Begriff, OpenSpec-Ablauf | Vertiefung | Nr. 11, 12, 31 |
  | Testen | Begriff | Testarten, Testcontainers | Nr. 18 bis 23 |

- **Der Katalog liegt in diesem Repository**, als eigene Datei neben `curriculum.yaml`.
  Prüfung und Build sind hier schon vorhanden. `curriculum.yaml` bleibt auf den
  3. Jahrgang beschränkt; P6 (ein Repository je Jahrgang für die Module) gilt weiter.
- **Begriffsbestimmungen an einer Stelle, zweisprachig.** Jeder Begriff hat genau eine
  maßgebliche Definition auf Englisch und Deutsch; alle anderen Stellen verweisen darauf.
  Der 3. Jahrgang wird auf Englisch unterrichtet, die Matura ist deutsch.
- **Der Maturakatalog ist das Zielbild.** Jede seiner 31 Fragen ist einem Eintrag
  zugeordnet. Fragen ohne Material werden als Lücke ausgewiesen. Öffentlich steht nur die
  Nummer der Frage, weder Titel noch Aufgabentext oder Lösung; die Einträge heißen nach
  unseren eigenen Themen.
- **Verzeichnisse für Tests sind ein Ausschnitt** des Katalogs. Das Verzeichnis für die
  5AHITM (`testvorbereitung.adoc` in deren Lecture Notes) ist das erste und dient als Muster.
- **Neue Linie für noch nicht geschriebene Module des 3. Jahrgangs:** Compose und minikube
  werden nur noch zum Einordnen und Nutzen geschrieben. Die Spec
  `curriculum/praxis-container` verlangt nicht mehr und bleibt gleich. Grundlage für
  minikube ist das Lab `quarkus-seminar/2024-lab-minikube` (Deployment und Service). Die
  Labs mit Datenbank
  (`2024-lab-minikube-pvc`, `demo-quarkus-webapp-postgres-k8s`) sind für den 4. Jahrgang
  vorgesehen.

### Bleibt unverändert

- Das Curriculum des 3. Jahrgangs gilt im Schuljahr 2026/27 weiter: Themen, Reihenfolge,
  Budget und fertige Module.
- Die Themen-IDs in `curriculum.yaml` bleiben stabil; das HTL-Quiz ordnet seine Fragen
  darüber zu.
- Der bestehende Fragenkatalog wird nicht migriert (P8), er wird verlinkt.

### Nicht Teil dieses Changes

- Neue Inhalte für den 4. Jahrgang: Qualitätssicherung, Design Patterns, Architekturen.
  Dafür folgt ein eigener Change; der Katalog zeigt nur die Lücken.
- Eine gemeinsame Site für alle Jahrgänge oder ein Umzug der Module.

## Befund

Grobe Zuordnung per Stichwortsuche am 2026-12-18, vor der Umsetzung zu prüfen:

| Stand | Maturafragen |
|---|---|
| Modul vorhanden, ganz oder teilweise | 1, 4, 5, 7, 10 bis 13, 17, 24 bis 29, 31 |
| Modul geplant | 14, 15 |
| kein Modul | 2, 3, 6, 8, 9, 16, 18 bis 23, 30 |

Es fehlen damit vor allem Projektorganisation, Planung, Usability, Qualitätssicherung und
DevOps.

Widersprüche zwischen den Quellen, die der Katalog auflösen muss:

- **Gliederung des Pflichtenhefts:** Das Curriculum folgt den sieben Kapiteln des
  Manz-Buchs, die Vorlage der Klassen hat zusätzlich das Kapitel „Problemstellung“. Für den
  Test der 5AHITM gilt die Vorlage.
- **Datum eines Themas:** `taught.yaml` führt bei mehreren Terminen den späteren, der
  Skill `generate-pool` des HTL-Quiz den früheren.

## Entscheidungen des Lehrenden (2026-12-18)

- Der Katalog liegt in `curriculum-syp3`, nicht in einem eigenen Repository.
- Von den Maturafragen stehen nur die Nummern öffentlich.
- Die Begriffsbestimmungen sind zweisprachig.
- Compose und minikube im 3. Jahrgang: nur einordnen und nutzen.
- Der Katalog umfasst alles, was der Maturakatalog ITP verlangt, also auch
  Qualitätssicherung und CI/CD. Reine Programmierthemen bleiben bei SEW.
- Design Patterns und Architekturen kommen als Themen des 4. Jahrgangs ohne Maturanummer in
  den Katalog. Sie werden später eventuell behandelt, damit die Schüler die Ergebnisse von
  KI-Agenten beschreiben und beurteilen können.

## Capabilities

### New Capabilities

- `curriculum/stoffkatalog`: Begriffe und Themen über die Jahrgänge 3 bis 5, mit Stufe je
  Jahrgang, Verweis auf das Material, Zuordnung zu den Maturafragen und Ausweis der Lücken
- `curriculum/begriffsbestimmungen`: eine maßgebliche, zweisprachige Definition je Begriff,
  auf die alle anderen Stellen verweisen

### Modified Capabilities

Keine. Unter `openspec/specs/` gibt es noch keine archivierten Capabilities; die laufenden
Changes `define-syp3-curriculum` und `setup-curriculum-repository` bleiben unberührt.

## Impact

- **Dieses Repository:** zwei neue Datendateien neben `curriculum.yaml` (Katalog und
  Begriffe), ein Generator und Prüfungen
- **Module `compose-*` und `minikube-*`** (geplant): Zuschnitt wie oben
- **`htl-quiz`:** liest Themen-IDs aus `curriculum.yaml`; keine Änderung nötig, solange sie
  stabil bleiben
- **Lecture Notes der Klassen:** Testverzeichnisse verweisen auf Einträge des Katalogs
