## Purpose

Vermittelt den beruflich tragfähigen Umgang mit KI-Agenten in der Softwareentwicklung —
zuerst als Übersicht über die Stufen der Arbeit mit Agenten, dann in Tutorials, vom
Agenten am eigenen Rechner bis zu parallel arbeitenden Agenten, und mit der
Verantwortung für das Ergebnis beim Schüler.

## ADDED Requirements

### Requirement: Stufen der Arbeit mit KI-Agenten einordnen
Der Schüler SHALL die Stufen Prompt, Context, Harness, Loop und Graph engineering
benennen, je mit einem Beispiel erklären und eine Arbeitsweise der passenden Stufe
zuordnen können.

#### Scenario: Arbeitsweise einordnen
- **WHEN** dem Schüler eine Arbeitsweise begegnet, etwa ein Continuation Prompt, ein
  Skill oder eine Schleife, die den Agenten wiederholt aufruft
- **THEN** ordnet er sie einer Stufe zu und sagt, welches Problem sie löst

#### Scenario: Gedächtnis von Hand oder automatisch
- **WHEN** der Schüler Continuation Prompt und Dreaming vergleichen soll
- **THEN** nennt er beide als Context engineering, den einen von Hand, das andere
  automatisch zwischen den Sessions, und das Risiko, dass falsche Notizen dauerhaft
  werden

### Requirement: Geltungsbereich der Konfiguration unterscheiden
Der Schüler SHALL globale und projektspezifische Vorgaben für einen Agenten
unterscheiden und wissen, in welcher Datei sie stehen, und Skills, Commands und
MCP-Server je mit einem Satz erklären können.

#### Scenario: Wiederkehrende Vorgabe
- **WHEN** dieselbe Vorgabe in jeder Sitzung wiederholt werden müsste
- **THEN** legt der Schüler sie dauerhaft ab — projektspezifisch versioniert im Repo,
  wenn sie für das Team gilt, global, wenn sie nur für ihn gilt

### Requirement: Arbeit über eine Sitzungsgrenze hinweg fortsetzen
Der Schüler SHALL den Continuation-Zyklus anwenden: einen Continuation Prompt im Ordner
`continuations` anlegen lassen, ihn regelmäßig aktualisieren lassen, den Kontext
spätestens bei 25 % Belegung mit `/clear` leeren und den Continuation Prompt wieder
einlesen lassen.

#### Scenario: Kontext füllt sich
- **WHEN** die Kontextbelegung einer Sitzung 25 % erreicht
- **THEN** lässt der Schüler den Continuation Prompt aktualisieren, leert den Kontext
  und setzt nach dem Einlesen ohne Wiederholung der Vorgeschichte fort

### Requirement: Agenten-Sitzung lokal und entfernt betreiben
Der Schüler SHALL eine Agenten-Sitzung in tmux starten, detachen und wieder aufnehmen,
ihr mit `/rename` einen sprechenden Namen geben und sie mit `/remote-control` von einem
anderen Gerät aus steuern können — zuerst lokal, dann in einem Pod der LeoCloud, den
ein lokaler Agent angelegt hat.

#### Scenario: Laptop wird zugeklappt
- **WHEN** der Agent im Pod arbeitet und der Laptop des Schülers ausgeschaltet wird
- **THEN** läuft die Sitzung in tmux weiter und ist über `/remote-control` erreichbar

#### Scenario: Yolo-Modus
- **WHEN** der Schüler den Agenten ohne Rückfragen arbeiten lässt
- **THEN** tut er das nur in einer abgegrenzten Umgebung wie dem Pod und begründet,
  welche Grenze die Umgebung zieht

### Requirement: Wiederholende Abläufe agentenunabhängig ausführen und begrenzen
Der Schüler SHALL einen Ralph-Loop einrichten, der einen Agenten mit demselben Prompt
wiederholt aufruft und seinen Zustand in Dateien im Repo hält, den Agenten darin
austauschen und ein Abbruchkriterium dafür angeben können.

#### Scenario: Anderer Agent
- **WHEN** statt Claude ein anderer Agent, etwa die Antigravity CLI, verwendet werden soll
- **THEN** tauscht der Schüler nur den Aufruf in der Schleife aus

#### Scenario: Ablauf kommt nicht zum Ende
- **WHEN** ein wiederholender Ablauf sein Ziel nicht erreicht
- **THEN** bricht er anhand des festgelegten Kriteriums ab, statt endlos zu laufen

### Requirement: Teilaufgaben als Graph ausführen
Der Schüler SHALL eine Aufgabe in Teilaufgaben zerlegen, festlegen, welche parallel,
nacheinander oder bedingt laufen, parallele Teilaufgaben in eigenen git-Worktrees
bearbeiten lassen und die Ergebnisse zusammenführen können.

#### Scenario: Zwei Agenten gleichzeitig
- **WHEN** zwei Teilaufgaben gleichzeitig von Agenten bearbeitet werden
- **THEN** arbeitet jeder in einem eigenen Worktree auf eigenem Branch, und die
  Ergebnisse kommen über Merge und Review zusammen

### Requirement: Verantwortung für das Ergebnis bleibt beim Schüler
Der Schüler SHALL von einem Agenten erzeugte Ergebnisse prüfen, bevor er sie übernimmt,
und für jede übernommene Stelle erklären können, was sie tut und warum sie so
aussieht.

#### Scenario: Mündliche Prüfung über eigenen Projektcode
- **WHEN** der Schüler zu einer Stelle seines Projekts befragt wird
- **THEN** erklärt er Zweck und Funktionsweise, unabhängig davon, wer oder was sie
  erzeugt hat

#### Scenario: Ergebnis wirkt plausibel, ist aber falsch
- **WHEN** ein erzeugtes Ergebnis überzeugend aussieht
- **THEN** prüft der Schüler es gegen die Anforderung, bevor er es übernimmt
