# curriculum/stoffkatalog Specification

## Purpose

Zeigt über die Jahrgänge 3 bis 5 hinweg, wo ein Thema eingeführt, wo es vertieft und wo es
zur Matura geprüft wird, und macht sichtbar, wozu noch Material fehlt.

## Requirements

### Requirement: Der Katalog verweist und enthält keinen Stoff
Ein Eintrag des Stoffkatalogs SHALL nur Name, Einordnung und Verweise tragen. Erklärtext,
Aufgaben und Fragen MUST NOT im Katalog stehen, sondern dort, wohin er verweist.

#### Scenario: Lehrender sucht Material zu einem Thema
- **WHEN** der Lehrende einen Eintrag öffnet
- **THEN** findet er je Jahrgang, was dort geschieht, und die Verweise auf das Material

#### Scenario: Erklärung soll ergänzt werden
- **WHEN** zu einem Thema eine Erklärung fehlt
- **THEN** entsteht sie in einem Modul oder einer anderen Quelle, und der Katalog erhält
  nur den Verweis

### Requirement: Der Katalog umfasst SYP und ITP
Der Katalog SHALL alles umfassen, was der Maturakatalog ITP verlangt und was SYP im 3. und
4. Jahrgang unterrichtet. Reine Programmierthemen gehören zu SEW und MUST NOT aufgenommen
werden, auch wenn der bestehende Fragenkatalog sie enthält.

#### Scenario: Thema der Qualitätssicherung
- **WHEN** Testarten oder CI/CD eingeordnet werden
- **THEN** stehen sie im Katalog, obwohl sie beim Programmieren angewendet werden

#### Scenario: Thema eines Frameworks
- **WHEN** ein Thema nur ein Framework oder eine Programmiersprache betrifft, etwa
  Quarkus, JPA oder Angular
- **THEN** erhält es keinen Eintrag

### Requirement: Jeder Eintrag trägt eine Stufe je Jahrgang
Ein Eintrag SHALL für jeden Jahrgang, in dem das Thema vorkommt, eine Stufe nennen:
einordnen und nutzen, vertiefen oder wiederholen. Ohne eigene Angabe SHALL im 3. Jahrgang
„einordnen und nutzen“, im 4. „vertiefen“ und im 5. „wiederholen“ gelten.

#### Scenario: Deployment über die Jahrgänge
- **WHEN** der Eintrag zu Deployment angezeigt wird
- **THEN** ist erkennbar, dass der 3. Jahrgang den Begriff einordnet und eine App deployt
  und der 4. Jahrgang ins Detail geht

#### Scenario: Abweichung vom Regelfall
- **WHEN** ein Thema im 3. Jahrgang bereits im Detail behandelt wird
- **THEN** nennt der Eintrag die abweichende Stufe ausdrücklich

### Requirement: Strukturangaben werden nicht wiederholt
Verweist ein Eintrag auf ein Thema des Curriculums, SHALL er nur dessen ID nennen. Titel,
Jahrgang und Bearbeitungsstand MUST aus dem Curriculum-Modell stammen.

#### Scenario: Thema wird in den 4. Jahrgang verschoben
- **WHEN** die Jahrgangszuordnung eines Themas im Curriculum-Modell geändert wird
- **THEN** erscheint es im Katalog beim nächsten Build unter dem neuen Jahrgang, ohne dass
  der Katalog bearbeitet wird

#### Scenario: Unbekannte Themen-ID
- **WHEN** ein Eintrag eine ID nennt, die im Curriculum-Modell nicht vorkommt
- **THEN** schlägt die Prüfung fehl und nennt Eintrag und ID

### Requirement: Jedes weiterführende Thema ist eingeordnet
Jedes Thema des Curriculum-Modells, das Voraussetzung für einen späteren Jahrgang ist,
SHALL in mindestens einem Eintrag des Katalogs vorkommen.

#### Scenario: Neues Thema ohne Eintrag
- **WHEN** ein Thema im Curriculum-Modell ergänzt wird, das für den 4. oder 5. Jahrgang
  vorausgesetzt ist, und kein Eintrag es nennt
- **THEN** schlägt die Prüfung fehl und nennt das Thema

#### Scenario: Thema ohne Folgejahrgang
- **WHEN** ein Thema für keinen späteren Jahrgang vorausgesetzt ist, etwa ein
  Meilenstein-Review
- **THEN** verlangt die Prüfung keinen Eintrag

### Requirement: Der Katalog verweist nur auf dauerhafte Quellen
Ein Eintrag SHALL nur auf Quellen verweisen, die über ein Schuljahr hinaus gepflegt
werden. Auf die Lecture Notes einer Klasse MUST NOT verwiesen werden; sie verweisen
umgekehrt auf den Katalog.

#### Scenario: Verweis auf eine Klassen-Organisation
- **WHEN** ein Eintrag auf eine Seite einer Klassen-Organisation verweist
- **THEN** schlägt die Prüfung fehl und nennt Eintrag und Adresse

### Requirement: Alle Maturafragen sind zugeordnet
Jede Nummer des geltenden Maturakatalogs SHALL mindestens einem Eintrag zugeordnet sein.
Der Katalog SHALL die Ausgabe des Maturakatalogs nennen, auf die sich die Nummern beziehen.

#### Scenario: Nummer ohne Eintrag
- **WHEN** eine Nummer des Maturakatalogs keinem Eintrag zugeordnet ist
- **THEN** schlägt die Prüfung fehl und nennt die Nummer

#### Scenario: Schüler bereitet sich auf eine Frage vor
- **WHEN** ein Schüler die Nummer einer Maturafrage nachschlägt
- **THEN** findet er die zugehörigen Einträge und deren Material

### Requirement: Von den Maturafragen ist nur die Nummer öffentlich
Der Katalog SHALL Maturafragen ausschließlich mit ihrer Nummer nennen. Titel, Aufgabentext,
Teilaufgaben und Lösungen MUST NOT im Repository oder auf der Site stehen.

#### Scenario: Zuordnung wird eingetragen
- **WHEN** ein Eintrag einer Maturafrage zugeordnet wird
- **THEN** nimmt der Katalog nur eine ganze Zahl an, und jede andere Angabe lässt die
  Prüfung fehlschlagen

#### Scenario: Eintrag entsteht nur wegen einer Maturafrage
- **WHEN** es zu einer Nummer noch kein eigenes Thema gibt
- **THEN** heißt der Eintrag nach dem Fachbegriff, und der Wortlaut der Frage wird nicht
  übernommen

### Requirement: Themen ohne Maturafrage sind zulässig
Ein Eintrag MAY ohne Maturanummer bestehen. Er SHALL dann angeben, wozu das Thema
unterrichtet wird, und MAY als optional gekennzeichnet sein.

#### Scenario: Design Patterns und Architekturen
- **WHEN** die Einträge zu Design Patterns und Architekturen angezeigt werden
- **THEN** stehen sie beim 4. Jahrgang, sind als optional erkennbar und nennen als Zweck,
  die Ergebnisse von KI-Agenten beschreiben und beurteilen zu können

#### Scenario: Zweck fehlt
- **WHEN** ein Eintrag weder eine Maturanummer noch einen Zweck trägt
- **THEN** schlägt die Prüfung fehl

### Requirement: Lücken werden ausgewiesen
Der Katalog SHALL ausweisen, zu welchen Einträgen und Jahrgängen Material fehlt. Ob
Material vorhanden ist, SHALL aus den Verweisen abgeleitet werden; ein geplantes Thema
zählt nicht als Material. Eine teilweise Lücke MAY als Hinweis eingetragen werden.

#### Scenario: Eintrag ohne Material
- **WHEN** ein nicht optionaler Eintrag weder auf ein fertiges Thema noch auf eine andere
  Quelle verweist
- **THEN** erscheint er in der Übersicht der Lücken

#### Scenario: Optionaler Eintrag ohne Material
- **WHEN** ein optionaler Eintrag noch kein Material hat
- **THEN** ist er als optional erkennbar und zählt nicht als Lücke

#### Scenario: Modul wird fertig
- **WHEN** das einzige Thema eines Eintrags auf fertig gesetzt wird
- **THEN** verschwindet der Eintrag beim nächsten Build aus der Übersicht der Lücken

#### Scenario: Lücken verhindern die Veröffentlichung nicht
- **WHEN** der Katalog Lücken enthält, aber keine Prüfung verletzt ist
- **THEN** wird die Site gebaut und veröffentlicht

### Requirement: Einträge sind dauerhaft adressierbar
Jeder Eintrag SHALL eine eindeutige, unveränderliche ID tragen und auf der Site unter einer
daraus gebildeten Sprungmarke erreichbar sein. Die IDs MUST NOT von der Nummer einer
Maturafrage abhängen.

#### Scenario: Neue Ausgabe des Maturakatalogs
- **WHEN** eine neue Ausgabe des Maturakatalogs die Fragen anders nummeriert
- **THEN** ändern sich nur die Zuordnungen, und bestehende Verweise auf Einträge
  funktionieren weiter

### Requirement: Testverzeichnisse sind Ausschnitte des Katalogs
Für eine Auswahl von Einträgen SHALL ein Verzeichnis mit Themen, Verweisen und
Maturanummern erzeugt werden können, das sich in die Lecture Notes einer Klasse übernehmen
lässt. Es SHALL auf Deutsch oder Englisch erzeugt werden können.

#### Scenario: Test der 5. Klasse
- **WHEN** der Lehrende die Einträge für einen Test auswählt und Deutsch verlangt
- **THEN** entsteht ein deutsches Verzeichnis, dessen Verweise auch außerhalb dieser Site
  funktionieren

#### Scenario: Unbekannter Eintrag in der Auswahl
- **WHEN** die Auswahl eine ID enthält, die es im Katalog nicht gibt
- **THEN** bricht die Erzeugung mit einer Meldung ab, die diese ID nennt
