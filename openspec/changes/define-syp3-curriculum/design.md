# Design: Curriculum SYP 3. Jahrgang

## Context

Motivation siehe `proposal.md` — Why.

Randbedingungen, die den Entwurf bestimmen:

- **30 Unterrichte à 3 UE**, Standardaufteilung 1 UE Theorie + 2 UE Praxis.
  Erfahrungsgemäß fallen ~5 Termine durch externe Veranstaltungen aus.
- **Governance ist gesetzt.** Projektantrag, Projektauftrag und Meilensteinplan sind in
  allen drei Projektformen (Jahresprojekt 3. Jg, zweijähriges Projekt 4./5. Jg,
  Diplomarbeit) verpflichtend. Der DA-Antrag verlangt zusätzlich eine Aufwandsschätzung
  in Stunden und eine Zuordnung „Verantwortlich" je Schüler.
- **Der DA-Antrag ist vorgehensmodell-neutral.** Er fragt nach Ausgangslage, Zielsetzung,
  Untersuchungsanliegen, geplantem Ergebnis, Meilensteinen und Terminen — nirgends nach
  Sprints, Phasen oder Iterationen.
- **Projektarbeit findet zu Hause statt.** Im Unterricht bleiben ~7 UE für Reviews und
  Hilfestellung.
- **Heterogene Geräte**: überwiegend Windows-Laptops, einzelne Macs.
- Quellenlage: Manz-Schulbuch (nur Textinhalte, keine Abbildungen), PUMA-Material zu
  Kreativitätstechniken und Nutzwertanalyse, UML-Skripten Uni Heidelberg,
  eigene Keynote zu Vorgehensmodellen.

## Goals / Non-Goals

**Goals:**

- Ein Curriculum, das die reale Arbeitsweise (spec-driven mit AI-Agenten) abbildet, ohne
  die für Diplomarbeit und Berufspraxis nötige Governance-Kompetenz zu verlieren
- Eine Unterrichtssequenz, die durch die Werkzeugabhängigkeiten begründet ist, nicht durch
  die Kapitelreihenfolge eines Lehrbuchs
- Ein Jahresrahmen, der Terminausfälle verkraftet, ohne dass Kerninhalte entfallen
- Eine einheitliche, vom Lehrenden beherrschte Lernumgebung

**Non-Goals:**

- Kein Ersatz der Governance-Artefakte durch openspec-Artefakte — sie koexistieren
- Keine Bindung des Curriculums an ein bestimmtes Tool; openspec ist die aktuelle Instanz
  eines Prinzips, nicht der Lerngegenstand selbst
- Keine vollständige UML-Ausbildung; Überblicksniveau genügt für das 3. Jg
- Keine Werkzeugvorgabe für die Schüler jenseits von Ubuntu-LTS bzw. macOS
- Keine Nutzwertanalyse im 3. Jg — `governance-weighted-scoring` ist nach jg4 verschoben
  (Nachtrag zu D6)

## Decisions

### D1 — Zweiteilung Governance / Durchführung

Governance (außen, eingefroren, verpflichtend) wird von der Durchführung (innen, frei
wählbar) getrennt. Klassisches Projektmanagement ist damit kein „Vorgehensmodell", das mit
SDD konkurriert, sondern eine eigene Ebene.

```plantuml
@startuml
skinparam monochrome true
skinparam shadowing false
rectangle "GOVERNANCE (außen, eingefroren)\nProjektauftrag, Ziele, Stakeholder,\nMeilensteinplan, Abnahme, Dokumentation" as G
rectangle "DURCHFÜHRUNG (innen, frei)\nfrüher: Scrum\njetzt: SDD / openspec" as D
G -down-> D : setzt Rahmen
D -up-> G : liefert Nachweise
@enduml
```

*Alternative:* SDD als Ersatz für klassisches PM lehren. Verworfen — die Governance ist
formal vorgeschrieben und wäre im 4./5. Jg nachzuholen.

*Alternative:* Bei Scrum bleiben. Verworfen — Story Points und Velocity setzen eine
Schätz- und Taktökonomie voraus, die durch Agenteneinsatz und Schuljahresrhythmus nicht
mehr trägt.

*Nachtrag 2026-12-01:* Teilweise zurückgenommen. Scrum ist wieder der Takt der
Durchführung, mit openspec-Changes als Backlog-Einträgen und ohne Story Points und
Velocity (D17).

### D2 — `specs/` ersetzt das Pflichtenheft, der Projektauftrag bleibt Beurteilungsanker

Das Pflichtenheft entfällt. Der Soll-Zustand wird als `specs/<capability>/spec.md`
formuliert und durch `changes/` fortgeschrieben. Beurteilt wird gegen den eingefrorenen
Projektauftrag, gebaut wird gegen die specs.

| Antragsfeld (DA / Projektauftrag) | openspec-Artefakt |
|---|---|
| Ausgangslage | `openspec/config.yaml` → `context:` |
| Zielsetzung | Menge der `specs/` (Capabilities) |
| Individuelle Themenstellung je Schüler | Zuschnitt der `changes/` je Schüler |
| Untersuchungsanliegen | `proposal.md` → Why / offene Fragen |
| Geplantes Ergebnis | `spec.md` → Requirements + Scenarios |
| Meilenstein + Datum | Change archiviert bis Datum |
| Spalte „Verantwortlich" | Change-Ownership + git-Historie |
| Projektfortschritt | `openspec list` / `openspec status` |

*Begründung:* Ohne fixierten Vergleichspunkt könnte ein Team die specs unterwegs an das
anpassen, was fertig geworden ist, und wäre per Definition vollständig. Die Differenz
zwischen Projektauftrag und Endstand wird durch `changes/archive/` sichtbar und ist selbst
Lerngegenstand (Scope-Management).

*Optional:* Initiale Spec-Menge per git-Tag (`baseline-v1`) markieren — das „Pflichtenheft"
ist dann ein `git diff` entfernt.

*Formstruktur:* Die Governance-Artefakte des 3. Jahrgangs folgen der Feldstruktur des
DA-Antrags, damit die Schüler im 5. Jahrgang ein bekanntes Formular ausfüllen. Die
Feldbezeichner der Vorlage sind zweisprachig:

```adoc
== Ausgangslage / Initial situation
== Untersuchungsanliegen / Research objective
== Geplantes Ergebnis / Planned deliverable
```

Das Formular ist deutsch, die Unterrichtssprache englisch; Governance-Fachbegriffe werden
deshalb durchgehend in beiden Sprachen geführt. Begründung und Regelwerk in
`../setup-curriculum-repository/design.md` — P12.

### D3 — Vorgehensmodelle als drei Taktfrequenzen desselben Musters

Wasserfall, Scrum und SDD werden nicht als konkurrierende Schulen gelehrt, sondern als
Instanzen eines invarianten Musters (Ziel klären → Scope abgrenzen → Anforderung präzise
formulieren → bauen → verifizieren → Änderung kontrolliert einbringen) mit
unterschiedlichem Takt: Monate / Wochen / Minuten.

*Begründung:* Erlaubt es, Wasserfall und Scrum ehrlich kurz zu halten (je 1–2 UE), ohne den
Schülern das Vokabular zu nehmen, das sie in Diplomarbeit und Betrieb brauchen. Macht SDD
begründbar statt behauptet.

### D4 — UML von 8 UE auf 5 UE

Bleiben: Use-Case-, Klassen- (inkl. Objekt-) und Aktivitätsdiagramm. Zustandsdiagramm nur
im Überblick. Deployment-Diagramm wandert in den 4. Jg, wo es inhaltlich zum
Kubernetes-Block gehört. Darstellung durchgängig PlantUML.

*Trade-off:* Finanziert den neuen Brücken-Block. Objektdiagramm kostet neben dem
Klassendiagramm fast nichts; Zustandsdiagramme sind in 3.-Jg-Projekten selten tragend.

*Nachtrag 2026-11-25 (Entscheidung des Lehrenden):* Die 5 UE bleiben, ihr Zuschnitt
ändert sich (D13). Aktivitäts- und Zustandsdiagramm teilen sich eine UE; die frei
werdende UE geht an Architekturdiagramme. Das Deployment-Diagramm bleibt damit im
3. Jg, nur die Kubernetes-Vertiefung wandert weiter in den 4. Jg (Aufgabe 4.1).

### D5 — Schätz-Hygiene statt Schätzverfahren

Function Points, COCOMO und Planning Poker entfallen. Stattdessen 1 UE: Zerlegen schlägt
Schätzen, Bandbreite statt Punktwert (Drei-Punkt), Schätzung ≠ Zusage ≠ Zielvorgabe,
Planning Fallacy, verschobene Unsicherheit bei Agenteneinsatz. Kalibrierung läuft gratis
über die Meilenstein-Reviews (geschätzt vs. tatsächlich).

*Begründung:* Parametrische Verfahren brauchen Kalibrierungsdaten, die Schüler nicht haben;
Velocity braucht stabile Sprints, die es im Schuljahr nicht gibt. Alle klassischen Verfahren
schätzen im Kern Implementierungsaufwand — genau den Posten, der durch Agenteneinsatz
geschrumpft ist. Verbleibende Unsicherheit liegt im Spezifizieren, Reviewen, Integrieren.

*Restrisiko:* Fragenkatalog und Manz-Buch nennen die Verfahren. Abgedeckt durch 10 Minuten
Namenskenntnis und Einordnung, keine Anwendungskompetenz.

### D6 — Kreativitätstechniken und Nutzwertanalyse als Paar

Divergieren (U3) und Konvergieren (U4) werden gekoppelt und jeweils sofort angewendet.
6-3-5 Brainwriting als die eine real durchgeführte Technik: erzeugt schriftliche Ergebnisse
(direkt Rohmaterial für die Projektanträge), alle beteiligen sich, ist durch Konstruktion
zeitgeboxt. Weitere Techniken nur benannt und eingeordnet.

Die Nutzwertanalyse macht die Projektauswahl kriterienbasiert und nachvollziehbar statt
willkürlich; die Schüler legen Kriterien und Gewichte selbst fest.

*Alternative:* Kreativitätstechniken in einen Praxis-Slot. Verworfen — Ideenfindung braucht
keinen Rechner, und die Praxis-Slots am Jahresanfang sind mit git belegt, das auf dem
kritischen Pfad liegt.

*Nachtrag 2026-10-05:* Die Nutzwertanalyse wird im 3. Jg nicht unterrichtet, sondern im
4. Jg (Entscheidung des Lehrenden). `governance-weighted-scoring` trägt `taught_in: jg4`
und keinen Unterricht mehr; das Modul bleibt fertig und auf der Site, die Mindmap zeigt
es unter der Wurzel `SYP4`. Die Theorie ab dem alten U5 rückt um einen Unterricht vor,
der letzte Theorieslot der Reserve (L27) ist frei. `governance-stakeholders-goals`
setzt jetzt `governance-idea-generation` voraus. Das Paar aus D6 ist damit im 3. Jg
getrennt: divergiert wird in jg3, konvergiert erst in jg4.

### D7 — Lernumgebung: Ubuntu-Partition oder macOS, kein WSL2

Ubuntu 26.04 LTS als Dual-Boot-Partition (≥ 100 GB) oder macOS. Ein klassenweites Setup
mit `apt`- und `brew`-Zweig etabliert den Standard; Aufbau und Ablage sind in
`../setup-curriculum-repository/design.md` — P9 entschieden (eigenes Repository
`klassen-setup`).

*Begründung:* Der Gewinn ist Umgebungsisolation, nicht Didaktik — eine saubere, einheitliche
Partition gegenüber N unterschiedlich verkonfigurierten Windows-Installationen. „Works on my
machine" verschwindet als Fehlerklasse.

*Alternative:* WSL2. Verworfen — WSL2 sitzt auf Windows und erbt dessen Fehlkonfiguration
(BIOS-Virtualisierung, Hyper-V-Features, Antivirus). Bei kaputtem Windows kein Fallback.

*Kein vorgeschalteter Live-USB-Test* (Nachtrag 2026-09-27). Ein Ubuntu-Live-USB mit
Persistenz würde vor der Partitionsänderung beweisen, dass die Hardware Linux bootet —
WLAN, Grafik, Platte. Der Stick muss aber vorher erstellt werden, und genau das leisten
erfahrungsgemäß zu wenige, sodass die Maßnahme ihre Wirkung ohnehin nicht entfaltet.

*Angenommenes Restrisiko:* Ein Gerät, dessen WLAN- oder Grafikchip unter Linux nicht
läuft, fällt erst nach der Partitionierung auf. Getragen wird das durch die
Hardware-Checkliste, die jeden vorab prüfbaren Punkt abdeckt, durch den
Troubleshooting-Puffer in U2 und dadurch, dass die Windows-Partition bestehen bleibt.

Ergänzungen zur Installationsanleitung: BitLocker-Recovery-Key **vorher** sichern,
Windows-Schnellstart deaktivieren, SATA-Modus auf AHCI prüfen (Intel RST), Secure Boot
beachten, Partition ≥ 100 GB, RAM ≥ 8 GB (16 empfohlen), Virtualisierung im BIOS aktivieren.

### D8 — asciidoctor, GitHub Actions und Pages in den git-Block integrieren

```
git I-IV               8 UE   Repo/Commit/Push, Branch/Merge, PR/Review, Konflikte
asciidoctor            2 UE   Syntax, Struktur, PlantUML-Einbindung
gh-actions + gh-pages  2 UE   Pipeline adoc -> HTML -> Pages
revealjs               2 UE   just-in-time vor der ersten Präsentation
```

*Begründung:* CI ohne Anwendungsfall bleibt abstrakt; „mein `.adoc` wird beim Push zur
Website" ist die kleinste sinnvolle Pipeline. Projektdokumentation fällt als Nebenprodukt
ab, statt am Jahresende zu entstehen. `ubuntu-latest` wird zur neutralen Instanz zwischen
Linux- und macOS-Geräten (Case-Sensitivity, Architektur).

### D9 — Reserve am Ende, gefüllt mit dem verzichtbarsten Inhalt

U26–U30 sind Reserve und tragen minikube. Fallen Termine aus, entfällt automatisch das
Entbehrlichste; Kerninhalte bleiben unberührt. Kubernetes wird im 4. Jg ohnehin vertieft
(dort Deployment in echte Cloud, im 3. Jg nur minikube lokal).

*Alternative:* Reserve gleichmäßig verteilen. Verworfen — dann trifft ein Ausfall zufälligen
Stoff statt des geplant Entbehrlichen.

### D10 — Sequenz folgt der Werkzeugkette

```
git  -->  AI-Grundlagen  -->  openspec  -->  specs statt Pflichtenheft
```

Der Projektstart ist nicht durch die Theorie begrenzt, sondern durch die Werkzeugverfügbarkeit.
Die Lücke zwischen Projektauftrag (HÜ nach U6) und Baseline-specs (HÜ nach U10) füllt sich
mit genau der Theorie, die erklärt, *warum* jetzt specs statt Pflichtenheft kommen.

Die tiefen AI-Themen (Harness Engineering, Loops, agentische Muster) liegen bewusst nach U10,
wenn die Schüler AI bereits am eigenen Projekt einsetzen.

### D11 — Nutzung des Manz-Schulbuchs

Recherchestand 2026-09-06, keine Rechtsberatung. Die Schulgebrauchs-Ausnahme des § 42
Abs 6 UrhG nimmt Werke aus, die ihrer Beschaffenheit und Bezeichnung nach für den
Unterrichtsgebrauch bestimmt sind. Ein Schulbuch ist genau das — die Ausnahme greift
also **nicht**, auch nicht auf Papier und auch nicht in Klassenstärke. § 42g (digitale
Nutzung) enthält dieselbe Ausnahme und deckt ohnehin nur einen abgegrenzten
Teilnehmerkreis, nicht das offene Netz.

Gleichzeitig sind Fakten und Erkenntnisse nie geschützt, nur ihre konkrete sprachliche
Darstellung.

```
ZULÄSSIG                                 UNZULÄSSIG
Inhalte in eigener Formulierung          Seitenkopien, Scans, PDF-Kapitel weitergeben
eigene Gliederung des Stoffs             Kapitelgliederung 1:1 übernehmen (§ 6)
Zitat mit Belegfunktion und Quelle       Abbildungen übernehmen
Verweis auf das Buch als Quelle          Verteilung an die Klasse, auch digital
```

*Folge für das Curriculum:* Das Buch bleibt inhaltliche Quelle. Die Gliederung folgt
ohnehin der Werkzeugkette (D10) und nicht der Kapitelfolge des Buchs, wodurch die
Sammelwerksfrage aus § 6 gar nicht erst entsteht. Die vorhandenen PDF-Kapitel dienen der
eigenen Vorbereitung und werden nicht verteilt.

*Verweis:* Die entsprechende Regelung für Bilder auf der öffentlichen Site steht in
`../setup-curriculum-repository/design.md` — P11.

*Nachtrag 2026-11-02 (Entscheidung des Lehrenden):* Projektantrag, Projektauftrag und
Pflichtenheft folgen der Gliederung des Buchs (Kap. 2 LE 2 und 5, Kap. 7 LE 2), in
eigener Formulierung und mit eigenen Diagrammen. Abweichungen mit Grund: Stakeholder
im Auftrag (die Abnahme hängt an Interessen), Nicht-Ziele Pflicht statt optional,
Felder des Diplomarbeitsantrags im Projektantrag. Ist-Zustand und Mengengerüst stehen
wie im Buch im Pflichtenheft, nicht im Auftrag. Das Pflichtenheft schreibt das Team
im Projekt einmal; danach übernehmen die specs seine Anforderungen.

### D12 — Folien „Vorgehensmodelle" in L19 und L20

Entscheidung des Lehrenden 2026-11-25. Quelle ist die eigene Präsentation
`assets/01.Vorgehensmodelle.pdf` (41 Folien, Keynote 2014), nicht das Manz-Buch; D11
betrifft sie nicht.

```
L19 process-waterfall        L20 process-scrum
  Folie 2  Arten (bereits      Folie 3      Einstieg (Dilbert)
           nachgezeichnet)     Folie 6      Extreme Programming, als agiler
  Folie 4  Wasserfall                       Verwandter von Scrum
  Folie 7  V-Modell            Folien 8-23  Manifest, Ablauf, Rollen, Backlog,
  Folie 5  Boehm: entfällt                  Schätzen, Sprint, Burndown
                               Folien 24-40 User Stories, INVEST,
                                            Akzeptanzkriterien
```

- Inhalte werden ins Englische übersetzt, Folie für Folie, ohne Kürzung über das
  Weglassen von Boehm hinaus. Die User Stories bleiben in L20, auch wenn die Lesson
  damit dicht wird; L23 setzt sie für den Vergleich mit dem Use Case voraus.
- Bilder mit deutschem Text werden auf Englisch nachgezeichnet, gleich von wem sie
  stammen: Folien 4, 7, 11 und die Mindmap auf Folie 14. Die Mindmaps hat der Lehrende
  selbst in Freeplane gezeichnet; nachgezeichnet wird nach den `.mm`-Dateien (sie
  zeigen auch zugeklappte Äste) als PlantUML `@startmindmap`, sonst als PlantUML oder
  SVG nach P11.
- Keynote-Tabellen und -Text (Folien 9, 10, 15-19, 23, 30, 32) werden zu englischen
  AsciiDoc-Tabellen und -Text, nicht zu Bildern.
- Fremde Bilder ohne deutschen Text werden 1:1 übernommen.
- *Nachtrag 2026-11-29:* Für das V-Modell nimmt L19 das eigene Bild des
  Lehrenden (`v-model-teacher.png`, deutsch, mit WAS/WIE-Trennung) statt der
  Nachzeichnung. Neu in L19: hybrides Projektmanagement — V-Modell als
  Makrosteuerung durch die Governance, Scrum als Mikrosteuerung durch das Team,
  als eigenes Diagramm abgeleitet aus dem Governance-Bild.

**Fremde Bilder als Zitat.** Der Lehrende stützt die Übernahme auf das Zitatrecht
(§ 42f UrhG) mit Quellenangabe. Auf der öffentlichen Site trägt das Zitat nur, wo das
Bild im Text besprochen wird; die Unterrichtsausnahme (§ 42g) deckt nur den
abgegrenzten Kreis (P11). Daraus:

```
im Text besprochen  (V-Modell, XP, Agile-Velocity-  -> Site, Bildunterschrift
Serie, Taskboard-Grafik, Burndown, Beispielkarten)     "(quoted: <Quelle>)"
dekorativ  (Rugby-Foto, Dilbert, Foto Taskboard)    -> nur Moodle, die Site
                                                       verweist darauf
```

`quoted` ist eine vierte Herkunftsklasse neben `own`, `free` und `unclear` (P11);
`tools/rights-report.py` muss sie kennen (Aufgabe 6.6).

### D13 — UML-Zuschnitt L21-L25

Entscheidung des Lehrenden 2026-11-25; ersetzt die Reihenfolge aus D4.

| Lesson | Topic | Inhalt |
|---|---|---|
| 21 | `uml-overview` | Wozu UML; Übersicht aller Diagrammtypen als PlantUML-WBS |
| 22 | `uml-class-object` | Klassendiagramm als Domain Object Model (DOM), Objektdiagramm |
| 23 | `uml-use-case` | Use-Case-Diagramm, Unterschied zur User Story (L20) |
| 24 | `uml-activity-state` | Aktivitäts- und Zustandsdiagramm, nur Grundelemente |
| 25 | `uml-architecture` | Komponenten- und Verteilungsdiagramm, C4 Level 1 und 2 |

Bisher `uml-activity` (wird `uml-activity-state`) und `uml-state-overview` (wird
`uml-architecture`).

**Übersicht nach UML 2.5**, nicht nach den Heidelberger Folien (UML 1.1: dort noch
Kollaborations- statt Kommunikationsdiagramm, alte Komponentennotation, kein Timing-
und Interaktionsübersichtsdiagramm). `*` markiert die in SYP 3 behandelten Diagramme,
C4 steht als Ergänzung daneben, weil es kein UML ist:

```
UML 2.5
+-- Structure diagrams
|   +-- Class *  Object *  Component *  Deployment *
|   +-- Package  Composite structure  Profile
+-- Behaviour diagrams
    +-- Use case *  Activity *  State machine *
    +-- Interaction diagrams
        +-- Sequence  Communication  Timing  Interaction overview
```

**Notation: nur, was das Projekt braucht.**

| Diagramm | behandelt | weggelassen |
|---|---|---|
| Class (DOM) | Klasse, Attribut mit Typ, Assoziation mit Name und Multiplizität, Komposition, Aggregation, Generalisierung (Vererbung), Assoziationsklasse, Enum; Realisierung und Abhängigkeit nur gezeigt, im DOM nicht verwendet | Operationen, Sichtbarkeit, Interfaces im DOM, Qualifizierer, Stereotype, n-äre Assoziation |
| Object | `name : Klasse`, Attributwerte, Links | alles andere |
| Use Case | Akteur, Use Case, Systemgrenze, Assoziation, `<<include>>`, Akteur-Generalisierung, kurze textuelle Beschreibung | `<<extend>>` mit Extension Points (höchstens erwähnt) |
| Activity | Start, Ende, Aktion, Verzweigung/Zusammenführung mit Bedingungen, Fork/Join, Swimlanes | Objektfluss, Signale, Ausnahmen, Regionen |
| State | Start, Ende, Zustand, Übergang `Ereignis [Bedingung] / Aktion` | zusammengesetzte Zustände, History, parallele Regionen |
| Component / Deployment | Komponente, angebotene/benötigte Schnittstelle, Knoten, Artefakt, Kommunikationspfad | Ports, Delegation, Ausführungsumgebungen im Detail |
| C4 | Level 1 Context, Level 2 Container | Level 3 und 4 (dafür Component und Class) |

**Nachtrag 2026-11-29 (Lehrender):** Aggregation ergänzt, mit dem Unterschied zur
Komposition (Teil wird mit dem Ganzen zerstört bzw. überlebt es); Beispiel Labor ◇
Gerät neben Gerät ◆ Zubehör. Übersicht aller sechs Beziehungsarten; Realisierung und
Abhängigkeit als Entwurfsbeziehungen gekennzeichnet. Begriff bleibt *Generalisierung*
(UML), *Vererbung* steht daneben.

**DOM statt Implementierungsmodell.** Klassendiagramme zeigen nur fachliche Entitäten,
vergleichbar einem ERD, ohne technische Klassen und ohne Operationen. Beispiele:
Ausleihe von Laborgeräten als Einstieg (die Assoziationsklasse an „Schüler leiht Gerät
von/bis"), Stundenplan und Fahrradverleih als Übungen. Keines der sechs Projektthemen
wird als Beispiel verwendet.

Die Heidelberger Folien bleiben Quelle für Begriffe und Beispiele, nicht für Notation.

### D14 — Inhalt von L18 `sdd-principle-not-tool`

Entscheidung des Lehrenden 2026-11-25.

```
  Prinzip (bleibt)                     Werkzeug (wechselt)
  Sollzustand steht schriftlich   <--  openspec/specs/
  Änderung als Delta              <--  openspec/changes/
  Prüfen vor dem Bauen            <--  proposal, Review
  Verifizieren an Szenarien       <--  Scenarios, Tests
  Abschließen, Stand nachziehen   <--  archive
                                       daneben: ein zweites SDD-Werkzeug
                                       und reines Markdown
```

- Kern: die Schritte des Musters aus D3 als Prinzip benennen, dann zwei oder drei
  Werkzeuge auf dieselben Zeilen legen.
- Übung: „openspec gibt es morgen nicht mehr. Wie führt euer Team die Specs weiter?"
- Abschluss: Überleitung zu L19/L20 — Wasserfall und Scrum füllen dieselben Zeilen in
  anderem Takt.

### D15 — Outputs, Outcomes und Benefits

Entscheidung des Lehrenden 2026-11-29. Quelle: PMflex-Projektmanagement-Leitfaden
(BVA), Abschnitt 2.1.3, übersetzt aus dem PM² Guide der Europäischen Kommission,
Abschnitt 2.1.3; *dis-benefit* aus PRINCE2.

- Kern in L4 `governance-stakeholders-goals`, mit Verweisen in L6 (Feld Nutzen,
  Projektergebnis = Outputs), L8 (Zielarten im Pflichtenheft) und L17 (die
  Abnahme prüft Outputs).
- Ergebnisziele werden als Wirkung (Outcome) formuliert, der Nutzen steht in
  Klammern. Outputs sind keine Ziele, sondern Anforderungen, die auf ein Ziel
  verweisen. Keine eigene Spalte für die Zielart Output/Outcome/Benefit.
- Ergebnisziel heißt im Text *result goal* statt *outcome goal*, damit
  *outcome* für die Wirkung frei ist.

### D16 — KI-Agenten: Übersicht plus Tutorials

Entscheidung des Lehrenden 2026-11-29; ersetzt den Zuschnitt der AI-Praxisthemen aus
den Open Questions (sieben Themen, Grundlagen und Kontext vor openspec). Grund: Die
bisherigen Module L8, L9, L11 und L12 sind zu grundsätzlich und zu detailliert auf
mehrere Lessons verteilt; Prompting kann als bekannt gelten.

**Zuerst eine Übersicht über alles, dann Übungen als Tutorials.**

```
  Fig. 1  Vibe coding vs. software engineering (bleibt)
                     |
                     v
  +--------------------------------------------------------------+
  | 5  Graph engineering    Teilaufgaben als Graph: parallel,     |
  |                         nacheinander, bedingt; Loop = Knoten  |
  | 4  Loop engineering     Act -> Observe -> Verify -> Iterate;  |
  |                         Ralph-Loop, agentenunabhängig         |
  | 3  Harness engineering  Tools, Skills, Commands, MCP, Rechte  |
  | 2  Context engineering  Continuation-Zyklus; Memory, Dreaming |
  | 1  Prompt engineering   Fragen formulieren (als bekannt)      |
  +--------------------------------------------------------------+
```

| Slot | bisher | neu |
|---|---|---|
| L8 | `ai-basics-prompting` | Übersicht: Fig. 1, die fünf Stufen, Scope und Konfiguration |
| L9 | `ai-context-continuation` | Tutorial 1 lokal: tmux, `/rename`, Continuation-Zyklus, `/remote-control` |
| L11 | `ai-harness-engineering` | Tutorial 2 LeoCloud: Agent-Pod im Yolo-Modus |
| L12 | `ai-agentic-loops` | Tutorial 3: Ralph-Loop mit Claude und Antigravity |
| L23 | `ai-result-verification` | bleibt |
| L25 | `ai-project-integration` | Tutorial 4: Graph engineering mit git-Worktrees |

Neue Themen-IDs werden mit der Umsetzung festgelegt (Aufgabe 7.1).

**L8 — Übersicht.** Nach Fig. 1 die fünf Stufen, je ein Absatz mit Beispiel. Davor
kurz:

- Geltungsbereich: global (`~/.claude/CLAUDE.md`) oder projektspezifisch
  (`./CLAUDE.md`, `AGENTS.md` für andere Agenten), versioniert im Repo.
- Skills, Commands, MCP-Server: je ein Satz und ein Beispiel. MCP wird nur benannt:
  vieles geht auch mit einem CLI-Werkzeug und einem Skill, und MCP-Tooldefinitionen
  belegen dauerhaft Kontext.
- Beispiel für Harness engineering aus der eigenen Schule: Die LeoCloud stellt eine
  `llms.txt` und einen Agent-Skill bereit; damit kennt der Agent die Regeln der
  Plattform. Nebenbei: Ein Agent liest auch Anweisungen in Webseiten.
- Dreaming bei Context engineering: die automatische Konsolidierung des Gedächtnisses
  zwischen den Sessions, das Gegenstück zum Continuation Prompt von Hand. Risiko:
  falsche Notizen werden dauerhaft; Memory-Dateien liest man nach wie Code. Keine
  eigene Übung.

**Continuation-Zyklus — nur die vier Schritte, nicht der Inhalt:**

```
  "create a continuation prompt in folder 'continuations'"
        |
        v
  arbeiten --> "update the continuation prompt" --> /clear (spätestens bei 25 %)
     ^                                                   |
     +----------------- "read continuations" <-----------+
```

**L9 — Tutorial lokal.** tmux-Session anlegen und detachen, Claude darin starten,
`/rename <name>` für einen sprechenden Sessionnamen, Continuation-Zyklus,
`/remote-control`.

**L11 — Tutorial LeoCloud.** Der lokale Agent erstellt das Deployment, im Pod läuft
Claude im Yolo-Modus (`--dangerously-skip-permissions`) — vertretbar, weil der Pod die
Grenze ist.

```
  Laptop                              LeoCloud, Namespace des Schülers
  claude --- kubectl apply ---------> Deployment + PVC (Home)
         --- kubectl exec ----------> tmux: claude --dangerously-skip-permissions
  Handy  <-- /remote-control -------- /rename <projekt>
```

- Vorab: LeoCloud-CLI installieren und `leocloud auth login` (User-Manual).
- Öffentliches Basis-Image mit `sleep infinity`, PVC als Home; Claude Code und tmux
  einmalig darin installiert. Kein eigenes Image, weil Docker erst ab L14 kommt.
- Jeder Schüler meldet sich mit `/login` mit seinem eigenen Konto an.
- Für git ein Fine-grained Token nur für das eine Repo.
- Ausblick, nicht umgesetzt: Der Pod-Agent startet je Projekt eigene Subagenten und
  Pods.
- Die Schüler installieren im Tutorial den LeoCloud-Skill so, wie `llms.txt` es
  vorsieht, in ihr Projekt-Repo (`.claude/skills/leocloud`, `.claude/skills/ghcr`) —
  zugleich die Übung zu Harness engineering. Nicht ins Curriculum-Repo.

**Ergebnis des LeoCloud-Tests (Aufgabe 7.2, 2026-11-29, Namespace des Lehrenden):**

| Prüfung | Ergebnis |
|---|---|
| Deployment `ubuntu:24.04`, `sleep infinity`, PVC (1 Gi) als `/root` | läuft; Pod Security `baseline` lässt root zu |
| Internet: `api.anthropic.com`, `github.com` | erreichbar |
| tmux, git, Claude Code installieren | geht (Claude Code 2.1.332, nach `~/.local/bin`) |
| Pod-Neustart | Home im PVC bleibt, Claude Code damit auch; tmux (apt) ist weg |
| `claude --dangerously-skip-permissions` als root | verweigert: „cannot be used with root/sudo privileges" |
| dasselbe mit `IS_SANDBOX=1` | startet |
| `leocloud auth login` auf einem entfernten Rechner | Weiterleitung auf `localhost` scheitert; geht mit `--port <p>` und SSH-Tunnel oder durch Zurückkopieren der Adresse |

Folgerungen (Entscheidung des Lehrenden 2026-11-29, 12b):

- Image bleibt `ubuntu` (7a); der `command` des Deployments installiert tmux bei jedem
  Start nach, Claude Code liegt im PVC-Home.
- Claude läuft im Pod mit `IS_SANDBOX=1`. Lernaussage: Das Werkzeug verweigert den
  Yolo-Modus als root; mit der Variable bestätigt man ausdrücklich, dass der Pod die
  Grenze ist.
- Die Schüler melden sich lokal bei der LeoCloud an; der lokale Agent arbeitet mit
  dieser `~/.kube/config`. Den Login startet der Schüler selbst, nicht der Agent (so
  verlangt es auch der LeoCloud-Skill).
- Der LeoCloud-Skill verlangt für Anwendungen ein selbst gebautes Image statt eines
  öffentlichen. Die Agent-Box ist ein Werkzeug, keine Anwendung; das Tutorial sagt das
  dem Agenten ausdrücklich.

Nachtrag 2026-11-30 (Entscheidungen 3a, 4a):

- Das User-Manual sagt, die LeoCloud sei nicht zur Software-Entwicklung gedacht
  (zuerst minikube). Der Lehrende ergänzt im Manual, dass eine Agent-Box als Werkzeug
  erlaubt ist; L11 verweist darauf.
- L11 hat vier Aufgaben im Unterricht. Skill-Installation und Fine-grained Token sind
  Vorbereitung zu Hause.

**L12 — Tutorial Ralph-Loop.** Eine Shell-Schleife ruft den Agenten mit demselben
Prompt immer wieder auf; der Zustand liegt in Dateien im Repo, nicht im Kontext. Der
Koordinator ist agentenunabhängig: dieselbe Schleife mit Claude und mit der
Antigravity CLI (`agy`). Abbruchkriterium als Pflicht.

Nachtrag 2026-11-30 (Entscheidungen 5a, 6a, 7a):

- Antigravity CLI statt Gemini CLI: Seit 18. 6. 2026 ist die Gemini CLI für
  Firmenlizenzen gedacht; das Gratis-Kontingent privater Google-Konten gibt es nur
  noch in `agy` (geprüft 2026-11-30, README von google-gemini/gemini-cli). `agy -p`
  und `--dangerously-skip-permissions` wie bei Claude Code; Installation nach
  `~/.local/bin`, Login mit Adresse und eingefügtem Code (im Container geprüft).
  Offen: ob `agy` den Login im Pod ohne D-Bus-Schlüsselbund speichert.
- Die Schleife läuft in der Agent-Box aus L11; lokal nur mit eng gefassten Rechten.
- Sie arbeitet die offenen Aufgaben eines openspec-Changes des eigenen Projekts ab,
  eine Aufgabe pro Runde. Ziel: keine offene Aufgabe, `check.sh` grün. Abbruch:
  `MAX_ROUNDS`, zwei Runden ohne Fortschritt, 30 Minuten pro Runde. Nach der Hälfte
  wird der Agent getauscht.

**L25 — Tutorial Graph engineering.** Eine Aufgabe wird in Knoten zerlegt; parallele
Knoten laufen je in einem eigenen git-Worktree auf eigenem Branch, danach Merge und
Review. Worktrees werden hier eingeführt, nicht beim Ralph-Loop: Ein einzelner Loop
braucht keinen.

Nachtrag 2026-11-30 (Entscheidungen 8a, 9a, 10a): Den Graphen koordiniert ein
Shell-Skript `graph/graph.sh` (Kanten: `&`/`wait`, Reihenfolge, `if`), agentenunabhängig
wie in L12; `claude -w`, `--tmux`, `--bg` werden als Abkürzungen nur für Claude genannt.
Er läuft in der Agent-Box. Die Schüler zerlegen einen openspec-Change ihres Projekts:
Gemeinsames zuerst, dann parallele Knoten je in eigenem Worktree auf einem Zweig des
Integrationszweigs `graph/<change>`, Merge bis zum ersten Konflikt, bei rotem Check die
Ralph-Schleife als Knoten, Review durch einen Agenten ohne Rechte (Diff im Prompt),
dann Pull Request nach `main` durch den Schüler. Den Merge-Konflikt übt eine Übung.

**Begriffe mit Quellen.** Loop und Graph engineering sind seit Mitte 2026 gebräuchlich
(geprüft 2026-11-29):

- Lulla, Nersesyan, Mohsenimofidi, Treude, Baltes: *Loop Engineering: Building Blocks,
  Adoption, and Impact*, arXiv:2608.21884 (2026). Befund: Von 217 Projekten mit
  Agenten-Loops committen die meisten die Konfiguration, aber kaum die State-Dateien —
  Argument für den Continuation Prompt im Repo.
- Feng et al.: *Graph Engineering in the Era of LLM Agents: From Individual
  Intelligence to System Intelligence*, arXiv:2608.21156 (2026).
- Anthropic: *Components of agent memory* (Dreaming).

Weitere vom Lehrenden genannte Quellen (Huang et al., Tieu et al., IBM, LangChain,
DataCamp) werden vor der Aufnahme in „Further reading" einzeln geprüft.

### D17 — Scrum-Board in GitHub Projects (Nachtrag 2026-12-01)

Die Schüler führen ihr Projekt mit GitHub Projects und Issues. Dafür gibt es ein
eigenes Praxismodul `scrum-github-projects` in U11, direkt nach der openspec-Praxis
(U10): Dort wissen sie, was ein Change ist, und das Board steht vor dem ersten
Meilenstein-Review. Die Praxis ab U11 rückt um einen Unterricht nach; minikube liegt
jetzt in U27–U29, `ai-tutorial-graph` in U26 (Reservezone).

Entscheidungen des Lehrenden (1a, 2a, 3a, 4a, 5a, 6a):

- *Ein Issue je openspec-Change.* Die Tasks bleiben in `tasks.md`; keine Sub-Issues,
  die sie doppeln. Ideen, Fehler und offene Fragen sind Issues ohne Meilenstein.
- *Scrum-Takt mit Changes als Backlog-Einträgen.* Sprint als Iteration-Feld, Sprintziel
  im README des Projects, Review und Retrospektive am Sprintende. **Ändert D1:** Scrum
  ist wieder der Takt der Durchführung, die Einträge im Backlog sind aber Changes, und
  Story Points und Velocity bleiben draußen (D5 gilt weiter). Fertig heißt: in `main`
  und archiviert.
- *Sprints von zwei Wochen*, also zwei Unterrichte; das Review passt in jeden zweiten
  Unterricht. (Antwort des Lehrenden „2a“ an der Stelle von Frage 6, gelesen als 6a.)
- *Meilensteine aus dem Projektauftrag als GitHub Milestones.* Scrum kennt keine
  Meilensteine, die Governance schon: Makrosteuerung außen, Scrum innen (D12, L20); ein
  Meilenstein umfasst mehrere Sprints.
- *Das Project gehört der GitHub-Organisation der Klasse* (2026/27: `2627-3ihif`, Team-Plan,
  Organisations-Projects eingeschaltet, geprüft 2026-12-01), nicht einem Schüler; mit dem
  Team-Repo verknüpft.

*Reihenfolge:* Die Praxis in U11 nutzt Scrum-Begriffe, die Theorie dazu kommt erst in
U20 (`process-scrum`). Das Modul erklärt deshalb die nötigen Begriffe in fünf Sätzen
und verweist auf die spätere Theorie.

*Geprüft (Dokumentation, 2026-12-01):* Iteration-Feld mit `@current`/`@previous`,
Filter `no:<Feld>`, die zwei standardmäßig aktiven Workflows (geschlossen bzw.
gemergt → Done), Schlüsselwörter `close`/`fix`/`resolve` nur bei Merge in den
Default-Branch, `gh project` braucht den Scope `project`, ein Iteration-Feld lässt sich
mit `gh project field-create` nicht anlegen (nur TEXT, SINGLE_SELECT, DATE, NUMBER).
Nicht ausprobiert: ein echtes Project in der Organisation.

*Nachtrag 2026-12-01 (Entscheidungen 1a, 2a):* Das Board ist Teil der Meilenstein-Reviews
(Kriterium „Way of working“, Archiv und Board am Bildschirm, Burn-up in der Prognose von
Review 2; Review 3 zeigt es ebenso, sobald das Modul geschrieben wird).
`ai-tutorial-graph` bleibt in U26 in der Reservezone. Dürfen Mitglieder der
Organisation keine Projects anlegen, legt der Lehrende sie an.

### D18 — SSH-Tutorial und CI/CD-Begriffe (Nachtrag 2026-12-18)

Anlass: Der Lehrende hat mit der Klasse das Diagramm „CI/CD - Pipeline" aus seiner Demo
https://htl-leonding-college.github.io/quarkus-jar-gh-actions-demo/ durchgearbeitet und
wünscht, daraus zu übernehmen, was passt — ohne die Oracle Cloud, weil die Klasse
cloud.htl-leonding.ac.at verwendet. Besonders wichtig: die Einrichtung von
SSH-Sitzungen (`create-oravm.html`).

Entscheidungen des Lehrenden (1a, 2a, 3a, 4a, 5a):

- *Neues Praxismodul `ssh-keys-and-sessions` in U12*, als Tutorial im Stil von D16:
  Schlüsselpaar je Zweck, Server-Login mit Schlüssel, `authorized_keys` und
  `known_hosts`, Alias in `~/.ssh/config`, `scp`, GitHub über SSH, Tunnel mit `-L`.
  Die PlantUML-Grafiken der Demo werden verwendet, soweit sie stimmen.
- *Vor `ai-tutorial-leocloud`*: Die Praxis ab U12 rückt um einen Unterricht nach;
  `review-milestone-3` liegt jetzt in U26, `ai-tutorial-graph` in U27, minikube in
  U28–U30. Budget Praxis 60 UE, die Reservezone ist voll belegt.
- *CI/CD-Begriffe als Abschnitt in `gh-actions-pages`* mit dem Diagramm des
  Lehrenden, ergänzt um das lokale git-Repository. Keynote läuft auf der VM nicht;
  der Lehrende hat die Folie selbst geändert und als `assets/gh-actions-pipeline.png`
  exportiert (im Modul `images/cicd-pipeline.png`, `(own)`).
- *Die Projekt-Pipeline endet beim Image in `ghcr.io`* (Continuous Delivery);
  Ausrollen auf minikube und LeoCloud bleibt ein bewusster Schritt von Hand. Die
  SSH-Verteilung der Demo wird erklärt, nicht gebaut.
- *Quelle:* die Demo in „Further reading", ohne eigenen Dank an Christian Aberger
  (er ist dort genannt).

*Übungsserver:* ein lokaler Container `lscr.io/linuxserver/openssh-server`
(gepinnt auf `10.3_p1-r2-ls247`, amd64 und arm64) mit Passwort für den ersten Login
und der Erweiterung `openssh-server-ssh-tunnel` (ohne sie ist `AllowTcpForwarding no`).
Begründung: Die LeoCloud ist ein Kubernetes-Cluster ohne SSH-Zugang; ein Container
braucht kein Konto und lässt sich in Sekunden neu bauen (Aufgabe zum geänderten
Host-Schlüssel). Docker wird vor `docker-basics` nur als eine Befehlszeile verwendet.

*Abweichungen von der Demo:* `ed25519` statt `rsa`/`ecdsa`; in der Grafik
`ssh-overview` liegt der öffentliche Schlüssel am Server in `authorized_keys`, nicht
als eigene Datei `htl_key.pub`. GitHub verwendet den Schlüssel `id_ed25519` aus
`setup-identity.sh`, Server bekommen `htl_key`.

*Geprüft (2026-12-18, auf der Ubuntu-VM):* Schlüssel, Passwort-Login,
`ssh-copy-id`, Login mit Schlüssel, Alias, `scp` hin und zurück, Befehl ohne Shell,
Tunnel `-L 9090:localhost:8080`, Warnung bei neuem Container und `ssh-keygen -R`,
Rückzug eines Schlüssels. Nicht geprüft: macOS und WSL, `ssh -T git@github.com` mit
einem Schüler-Konto.

### D19 — Inhalt von P25 `ai-result-verification` (Nachtrag 2026-12-18)

Entscheidungen des Lehrenden (1a, 2a, 3a, 4a, 5a):

- *Ablauf mit fünf Fragen:* Was war verlangt? Was wurde geändert, und war es verlangt?
  Tut es das Verlangte? Was beweist der grüne Build? Kann ich es erklären?
- *Geübt* wird zuerst an einem kurzen Beispiel im Modul (Spec und Diff mit eingebauten
  Fehlern), dann an einem Change des eigenen Projekts. Kein eigenes Übungs-Repo.
- *Erklären zu zweit:* Die andere Person wählt drei Stellen aus dem Diff. Ohne Note.
- *Festgehalten* wird die Prüfung als Abschnitt im Pull Request.
- *Begriffe:* `verification` und `hallucination`, auf Wunsch des Lehrenden dazu
  `validation`. Ausführlich steht die Abgrenzung in `process-waterfall`.
- *Abgrenzung:* Tests werden gelesen, nicht geschrieben. Tests schreiben, Testarten und
  Code-Qualität gehören zur Qualitätssicherung im 4. Jahrgang.

*Geprüft (2026-12-18):* Das Beispiel wurde gebaut: Build grün mit 3 Tests trotz der vier
eingebauten Fehler; die Ausgabe von `BookingCheck.java` in der Lösung ist die echte.

### D20 — Inhalt von P26 `review-milestone-3` (Nachtrag 2026-12-18)

Aufbau wie die Reviews 1 und 2, samt Board (D17). Leitfrage: Könnte das Projekt heute
abgenommen werden?

- *Abdeckungstabelle:* jedes Ziel des Projektauftrags mit Abnahmekriterium, Szenario und
  Ergebnis, auch die gestrichenen Ziele.
- *Generalprobe:* Das prüfende Team bedient das deployte System, das eigene Team hilft
  nicht (wie bei der Abnahme in `governance-acceptance`).
- *Nichts Neues mehr:* offene Issues sind nötig, bekannter Mangel oder weggelassen.
- *Schätzung gegen Wirklichkeit* mit einer Schlussfolgerung; verlangt von
  `projekt-governance` (Szenario „Meilenstein-Review“). Die Güte der Schätzung wird
  nicht beurteilt.

## Jahresrahmen

```
30 Unterrichte x 3 UE = 90 UE geplant
   U1      Einführung                             3 UE  =  1 T /  2 P
   U2-U25  Kernbetrieb                           72 UE  = 24 T / 48 P
   U26-U30 Reserve / Ausfallpuffer               15 UE  (davon 11 UE belegt, D17, D18)
```

Ein Unterricht besteht aus einem Theorieslot (1 UE) und einem Praxisslot (2 UE); ein
Thema füllt genau einen Slot (`setup-curriculum-repository` — P1). Alle UE-Zahlen sind
daher Vielfache dieser Slotgröße. **Verbindlich ist `curriculum.yaml`**; die Tabellen
hier sind die Vorgabe, gegen die der CI-Check prüft (P2, Prüfung 2).

**Theorie 26 UE = 26 Themen**

| Block | UE | Inhalt |
|---|---|---|
| `governance` | 9 | Projektbegriff, Ausgangslage, Kreativitätstechniken, Stakeholder, Zielsetzung, Projektauftrag, Schätz-Hygiene, Meilensteinplanung, Abnahme (8) + Leistungsfeststellung in der Reserve (1) |
| `vorgehen` | 10 | Vorgehensmodelle-Überblick, Wasserfall, Scrum (3) + SDD / openspec vertieft (5) + Brücke Governance ↔ SDD (2) |
| `modellierung` | 5 | UML: Überblick, Klassen/Objekt (DOM), Use-Case, Aktivität + Zustand, Architektur (D13) |
| `werkzeuge` | 2 | Kursüberblick U1 (1) + Was ist Software-Engineering (1) |

**Praxis 58 UE = 29 Themen à 2 UE** (D17: +1 Thema)

| Block | UE | Inhalt |
|---|---|---|
| Lernumgebung | 2 | Einrichtung in U1 |
| git + asciidoctor + gh-actions/Pages + revealjs | 14 | 7 Themen |
| AI inkl. openspec-Praxis | 14 | 7 Themen; die openspec-Praxis (U10) war in der ersten Fassung ohne Budgetposten |
| Docker (inkl. Multi-Arch) | 8 | 4 Themen |
| docker compose | 6 | 3 Themen |
| Meilenstein-Reviews | 6 | 3 Themen |
| Scrum-Board (GitHub Projects) | 2 | 1 Thema in U11 (D17) |
| minikube *(Reserve-Zone)* | 6 | 3 Themen |

*Abweichung gegenüber der ersten Fassung:* AI 15 → 14 UE und Reviews 7 → 6 UE. Beide
Zahlen waren ungerade und passen nicht in ein Raster aus Zwei-UE-Slots. Die frei
gewordene UE deckt den openspec-Praxisslot mit ab.

*Ungenutzt:* U30 sowie die Theorieslots von U27 bis U29 — 6 UE reiner Puffer
am Jahresende (D9; bis D17 waren es 8 UE).

## Eröffnungsseqünz

```
U1   VORSTELLUNGSEINHEIT (3 UE)
     Überblick Stoffgebiet (PlantUML-Mindmap), Organisation, Bewertung,
     Werkzeugkette (warum Linux, warum git, warum Doku als Code),
     Linux: Hardware-Checkliste -> Installation -> setup.sh,
     Hardware-Checkliste (RAM, Platz, Virtualisierung, Recovery-Key)
     HÜ: Checkliste abarbeiten, dann installieren

U    THEORIE (1 UE)                    PRAXIS (2 UE)                HÜ
--   --------------------------------  ---------------------------  --------------
 2   Projektbegriff, Ausgangslage      git I  (+30 min Trouble-      --
                                       shooting Setup)
 3   Kreativitätstechniken (6-3-5)     git II: branch, merge        Projektantrag
 4   Nutzwertanalyse -> Auswahl,       git III: PR, review          --
     Teambildung
 5   Stakeholder + Zielsetzung         git IV: conflicts, remotes   --
 6   Projektauftragsstruktur           asciidoctor Grundlagen       Projektauftrag
 7   Vorgehensmodelle-Überblick        gh-actions -> gh-pages       --
 8   SDD: warum specs                  AI I: Grundlagen, Prompting  --
 9   BRÜCKE Auftrag <-> specs          AI II: Kontext, Continuation --
10   Was ist Software-Engineering      openspec I+II                Baseline-specs
--------------------------------------------------------------------------------
     ab U11: Projekt läuft, restliche Theorie just-in-time
```

Der Projektantrag wird als `.adoc` im eigenen Repo geschrieben — git-Praxis und
Governance-Hausübung fallen zusammen.

*Nachtrag 2026-09-07:* Der Theorieslot von U10 war in der ersten Fassung frei. Er trägt
jetzt `what-is-software-engineering`, weil das Theoriebudget (26 UE) sonst nicht aufgeht
und der Begriff genau dort hingehört, wo die Schüler zum ersten Mal spezifizieren
statt zu programmieren.

## Stoffstruktur (Übersicht)

```plantuml
@startmindmap
* SYP 3. Jahrgang
** Governance
*** Projektbegriff / Ausgangslage
*** Kreativitätstechniken
*** Stakeholder / Zielsetzung
*** Projektantrag / Projektauftrag
*** Schätz-Hygiene
*** Meilensteinplanung / Abnahme
** Vorgehen
*** Wasserfall (Überblick)
*** Scrum (Überblick)
*** SDD / openspec
*** Brücke Governance <-> SDD
** Modellierung
*** Übersicht der Diagrammtypen
*** Klassen- / Objektdiagramm (DOM)
*** Use-Case-Diagramm
*** Aktivitäts- / Zustandsdiagramm
*** Komponenten- / Verteilungsdiagramm, C4
** Werkzeuge
*** Lernumgebung (Ubuntu / macOS, setup.sh)
*** git
*** asciidoctor / gh-actions / Pages
*** AI-Nutzung
*** Docker / compose
*** minikube
@endmindmap
```

## Risks / Trade-offs

| Risiko | Mitigation |
|---|---|
| Linux-Installation scheitert bei einzelnen Schülern und blockiert die Praxis ab U2 | Hardware-Checkliste **vor** dem Partitionieren; 30 min Troubleshooting-Puffer in U2; `setup.sh` reduziert Folgefehler; Recovery-Key-Pflicht in der Checkliste; die Windows-Partition bleibt als Arbeitsgerät bestehen |
| specs driften mit dem Ist-Stand, Beurteilbarkeit geht verloren | Projektauftrag eingefroren als Beurteilungsanker; optionaler git-Tag `baseline-v1`; `changes/archive/` als Änderungsnachweis |
| openspec ist ein junges Tool und ändert sich | Prinzip (SDD) ist Lerngegenstand, Tool ist die aktuelle Instanz; Curriculum-Struktur benennt das Prinzip, nicht das Kommando |
| Fragenkatalog / Matura fragt klassische Schätzverfahren ab | 10 Minuten Namenskenntnis und Einordnung im Governance-Block |
| Apple Silicon erzeugt arm64-Images, die im 4. Jg beim Cloud-Deployment brechen | Multi-Arch im Docker-Block explizit behandeln; `ubuntu-latest` in CI als Schiedsrichter |
| macOS-Standarddateisystem ist case-insensitiv → „bei mir geht's"-Fehler in gemischten Teams | CI auf `ubuntu-latest` als verbindliche Instanz, ab U7 verfügbar |
| Governance-Artefakte als Hausübung → schwache Qualität | Struktur-UE unmittelbar davor; Review im folgenden Unterricht; Nutzwertanalyse macht Antragsqualität sichtbar |
| Terminausfälle fressen Kerninhalte | Reserve am Ende, gefüllt mit minikube (D9) |
| Praxis-Slots am Jahresanfang vollständig durch git belegt | Ideenfindung braucht keinen Rechner und läuft im Theorie-Slot (D6) |

## Einführungsplan

1. Threads 2–5 klären: Speicherformat der Stoffstruktur, Publikationswege, Rechtslage
   Schulbuch, Detaillierungsgrad der Lernressourcen
2. `specs/` je Capability aus `proposal.md` schreiben (Lernziele als prüfbare Requirements)
3. `tasks.md` ableiten: Erstellung der Lernressourcen auf Englisch, `setup.sh`,
   Vorlagen-Repository für Schülerprojekte
4. Fragenkatalog-Umbau als eigener Change

## Open Questions

Stand 2026-09-07: durch `curriculum.yaml` beantwortet.

- ~~Schätzverfahren doch aufnehmen?~~ **Nein.** `governance-estimation-hygiene` (U15)
  behandelt Schätz-Hygiene; Function Points, COCOMO und Planning Poker werden dort nur
  benannt und eingeordnet.
- ~~Feinaufteilung der AI-UE~~ **Entschieden:** sieben Praxisthemen — Grundlagen und
  Kontext vor der openspec-Praxis (U8, U9), Vertiefung danach (U11, U12, U23, U25),
  dazu `openspec-hands-on` in U10.
- ~~Zeitpunkt des revealjs-Blocks~~ **U22**, unmittelbar vor dem dritten
  Meilenstein-Review in U24.

Offen bleibt nur, was von außerhalb abhängt: die Abstimmung mit dem 4./5. Jahrgang über
die Kubernetes-Vertiefung und die gepinnte JDK-Version (Aufgaben 4.1 und 4.2). Das
Deployment-Diagramm bleibt seit 2026-11-25 im 3. Jg (D13).
