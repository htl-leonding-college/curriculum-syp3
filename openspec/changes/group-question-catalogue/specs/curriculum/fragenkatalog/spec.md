# Spec Delta

## Purpose

Sammelt die Übungsfragen für SYP/ITP öffentlich und mit Lösung, geordnet danach, in welchem
Jahrgang man sie können muss, und versorgt das HTL-Quiz mit Fragen.

## ADDED Requirements

### Requirement: Jede SYP-Frage steht in genau einer Gruppe
Der Fragenkatalog SHALL die Gruppen Voraussetzungen, 3. Jahrgang, 4. Jahrgang und
5. Jahrgang in dieser Reihenfolge führen. Jede SYP-Frage SHALL in genau einer Gruppe stehen,
nämlich dort, wo die Antwort zum ersten Mal gebraucht wird.

#### Scenario: Schüler des 3. Jahrgangs lernt
- **WHEN** ein Schüler die Gruppe „3. Jahrgang“ öffnet
- **THEN** findet er dort alle Fragen, die in diesem Jahrgang neu dazukommen, nach Themen
  geordnet

#### Scenario: Thema erstreckt sich über zwei Jahrgänge
- **WHEN** ein Thema im 3. Jahrgang eingeführt und im 4. vertieft wird
- **THEN** steht jede Frage nur in der Gruppe, in der man ihre Antwort zuerst braucht

#### Scenario: Gruppe ohne Fragen
- **WHEN** eine Gruppe noch keine Frage enthält
- **THEN** ist sie sichtbar und nennt, wo es Material gibt

### Requirement: Voraussetzungen umfassen nur die Shell
Die Gruppe „Voraussetzungen“ SHALL einfache Shell-Befehle umfassen, die der SYP-Unterricht
ab der ersten Stunde verlangt. Jede Frage dieser Gruppe SHALL eine Lösung haben.

#### Scenario: Schüler prüft sein Vorwissen
- **WHEN** ein Schüler vor Beginn des 3. Jahrgangs die Voraussetzungen durcharbeitet
- **THEN** kann er jede Antwort selbst kontrollieren

### Requirement: Fragen außerhalb von SYP sind abgetrennt
Fragen zu anderen Fächern oder für Lehrende SHALL in einem eigenen Abschnitt nach den
Gruppen stehen. Sie MUST NOT an das Quiz weitergegeben werden.

#### Scenario: Frage zu einem Framework
- **WHEN** eine Frage nur Java oder Quarkus betrifft
- **THEN** steht sie im Abschnitt außerhalb von SYP und erscheint in keinem Quiz

### Requirement: Maturabezug ist ein Kennzeichen
Eine Frage MAY die Nummern der Maturafragen tragen, zu denen sie gehört. Das Kennzeichen
SHALL nur Nummern enthalten; Titel, Text und Lösungen der Maturafragen MUST NOT im
Fragenkatalog stehen.

#### Scenario: Vorbereitung auf die Matura
- **WHEN** ein Schüler den Filter „Matura“ wählt
- **THEN** sieht er alle Fragen mit Maturanummer, gleich in welcher Gruppe sie stehen

#### Scenario: Nummer gibt es nicht
- **WHEN** eine Frage eine Nummer trägt, die im geltenden Maturakatalog nicht vorkommt
- **THEN** schlägt die Prüfung fehl und nennt Frage und Nummer

### Requirement: Jede SYP-Frage trägt eine Stufe
Jede SYP-Frage SHALL als Foundation oder Advanced gekennzeichnet sein. Die Stufe nennt die
Schwierigkeit innerhalb der Gruppe und ist unabhängig vom Jahrgang.

#### Scenario: Filter nach Stufe
- **WHEN** ein Schüler eine Stufe wählt
- **THEN** bleiben nur Fragen dieser Stufe sichtbar, und Themen ohne passende Frage
  verschwinden

#### Scenario: Stufe fehlt
- **WHEN** eine SYP-Frage keine Stufe trägt
- **THEN** schlägt die Prüfung fehl und nennt die Frage

### Requirement: Fragen sind dauerhaft adressierbar
Jede Frage SHALL eine eindeutige Kennung tragen, die zugleich ihre Adresse auf der Seite ist.
Sie MUST NOT sich ändern, wenn die Frage umbenannt, verschoben oder anders eingestuft wird.
Adressen, die vor der Umstellung galten, SHALL weiter zum Ziel führen.

#### Scenario: Frage wechselt die Gruppe
- **WHEN** eine Frage vom 3. in den 4. Jahrgang verschoben wird
- **THEN** führen bestehende Links weiter zu ihr, und das Quiz erkennt sie wieder

#### Scenario: Alter Link auf ein Thema
- **WHEN** jemand einen Link auf einen bisherigen Abschnitt öffnet, etwa zu Docker
- **THEN** landet er bei diesem Thema

#### Scenario: Kennung fehlt oder kommt doppelt vor
- **WHEN** eine Frage keine Kennung hat oder zwei Fragen dieselbe
- **THEN** schlägt die Prüfung fehl und nennt die Fragen

### Requirement: Fehlende Lösungen werden ausgewiesen
Die Prüfung SHALL alle SYP-Fragen ohne Lösung auflisten. Eine fehlende Lösung MUST NOT die
Veröffentlichung verhindern, außer in der Gruppe „Voraussetzungen“.

#### Scenario: Frage ohne Lösung im 3. Jahrgang
- **WHEN** eine Frage des 3. Jahrgangs keine Lösung hat
- **THEN** nennt die Prüfung sie, und die Seite wird veröffentlicht

### Requirement: Fragen des Curriculums werden verlinkt
Die Fragen der Curriculum-Module SHALL in den Modulen bleiben. Der Fragenkatalog SHALL beim
passenden Thema darauf verweisen und MUST NOT ihren Text übernehmen.

#### Scenario: Schüler sucht mehr Fragen zu einem Thema
- **WHEN** ein Schüler ein Thema des 3. Jahrgangs öffnet, zu dem es Module gibt
- **THEN** findet er einen Link zu deren Fragen und den Hinweis, dass sie englisch sind

### Requirement: Das Quiz wählt Fragen nach Gruppe
Der Fragenkatalog SHALL dem Quiz zu jeder Frage Kennung, Gruppe, Thema, Stufe, Text und
Lösung liefern. Für einen Fragenvorrat SHALL der Lehrende die Gruppen wählen können.

#### Scenario: Vorrat für den 3. Jahrgang
- **WHEN** der Lehrende Voraussetzungen und 3. Jahrgang wählt
- **THEN** entstehen nur Fragen aus diesen beiden Gruppen und aus Themen, die als behandelt
  markiert sind

#### Scenario: Frage des 4. Jahrgangs zu einem Thema des 3. Jahrgangs
- **WHEN** Kubernetes im 3. Jahrgang behandelt ist und eine Frage zu Kubernetes in der
  Gruppe „4. Jahrgang“ steht
- **THEN** kommt sie nicht in den Vorrat des 3. Jahrgangs

### Requirement: Das Quiz stellt öffentliche Fragen umformuliert
Eine Quizfrage, die auf einer öffentlichen Frage beruht, MUST NOT deren Wortlaut
übernehmen. Bewertungsschlüssel und Punkte MUST NOT im Fragenkatalog oder in einem anderen
öffentlichen Repository stehen.

#### Scenario: Schüler hat die Lösung auswendig gelernt
- **WHEN** ein Schüler eine Katalogfrage samt Lösung auswendig kennt und im Quiz die
  zugehörige Frage erhält
- **THEN** ist die Aufgabe anders gestellt, etwa mit einem anderen Beispiel, und prüft
  denselben Inhalt

### Requirement: Verwendete Quizfragen kommen in den Katalog
Eine Frage, die es nur im Quiz gibt, SHALL in den Fragenkatalog übernommen werden können,
wenn sie in einem Quiz verwendet wurde und der Lehrende sie dafür ausgewählt hat. Sie SHALL
dort eine Gruppe, eine Stufe und eine Lösung ohne Bewertungsschlüssel erhalten.

#### Scenario: Frage wurde noch nie gestellt
- **WHEN** eine Quizfrage noch in keinem Quiz verwendet wurde
- **THEN** wird sie nicht zur Übernahme vorgeschlagen

#### Scenario: Inhalt steht schon öffentlich
- **WHEN** eine verwendete Quizfrage auf einer Frage des Katalogs oder des Curriculums
  beruht
- **THEN** wird sie nicht zur Übernahme vorgeschlagen

#### Scenario: Entwurf enthält Bewertungsangaben
- **WHEN** der Entwurf für den Katalog noch Punkte oder einen Bewertungsschlüssel enthält
- **THEN** bricht die Übernahme ab und nennt die Frage

### Requirement: Veröffentlichte Quizfragen werden nicht mehr wörtlich gestellt
Sobald eine Quizfrage im Fragenkatalog steht, MUST NOT das Quiz sie in derselben Fassung
einem Schüler zuteilen. Eine umformulierte Fassung MAY in den Vorrat kommen.

#### Scenario: Nächstes Quiz nach der Veröffentlichung
- **WHEN** eine Quizfrage in den Katalog übernommen wurde und ein neues Quiz startet
- **THEN** wird sie nicht zugeteilt, und frühere Ergebnisse mit dieser Frage bleiben
  erhalten
