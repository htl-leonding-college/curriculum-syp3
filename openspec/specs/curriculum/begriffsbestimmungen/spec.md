# curriculum/begriffsbestimmungen Specification

## Purpose

Gibt jedem zentralen Begriff aus SYP und ITP genau eine maßgebliche Definition auf
Englisch und Deutsch, auf die Module, Stoffkatalog und Lecture Notes verweisen.

## Requirements

### Requirement: Ein Begriff hat genau eine maßgebliche Definition
Jeder aufgenommene Begriff SHALL genau eine Definition haben. Alle anderen Stellen, die
den Begriff bestimmen wollen, SHALL auf diese Definition verweisen.

#### Scenario: Schüler schlägt einen Begriff nach
- **WHEN** ein Schüler „Deployment“ nachschlägt
- **THEN** findet er eine Definition und keine zweite, die davon abweicht

#### Scenario: Begriff doppelt eingetragen
- **WHEN** dieselbe Benennung bei zwei Begriffen eingetragen ist
- **THEN** schlägt die Prüfung fehl und nennt beide Einträge

### Requirement: Definitionen sind zweisprachig
Jeder Begriff SHALL Benennung und Definition auf Englisch und auf Deutsch tragen. Beide
Fassungen SHALL dasselbe aussagen.

#### Scenario: Eine Sprache fehlt
- **WHEN** ein Begriff als freigegeben gilt und eine der vier Angaben fehlt
- **THEN** schlägt die Prüfung fehl und nennt den Begriff

#### Scenario: Begriff heißt in beiden Sprachen gleich
- **WHEN** ein Begriff wie „Deployment“ auch im Deutschen verwendet wird
- **THEN** ist die Benennung in beiden Sprachen eingetragen, auch wenn sie gleich lautet

### Requirement: Gleichbedeutende Benennungen sind aufgeführt
Ein Begriff MAY weitere zulässige Benennungen je Sprache tragen. Eine davon SHALL als
bevorzugte Benennung erkennbar sein.

#### Scenario: Zwei deutsche Wörter für einen Begriff
- **WHEN** in den Quellen zwei deutsche Wörter für denselben englischen Begriff vorkommen
- **THEN** zeigt der Begriff die bevorzugte Benennung und die weitere als Synonym

### Requirement: Definitionen gelten erst nach Freigabe
Eine Definition SHALL erst als maßgeblich erscheinen, wenn der Lehrende sie freigegeben
hat. Nicht freigegebene Begriffe SHALL als offen erkennbar sein, ihr Entwurfstext MUST NOT
auf der Site stehen.

#### Scenario: Entwurf eines Agenten
- **WHEN** ein KI-Agent eine Definition entworfen und der Lehrende sie nicht freigegeben hat
- **THEN** zeigt die Site den Begriff als offen und ohne Text

### Requirement: Die Herkunft einer Definition ist genannt
Jede Definition SHALL ihre Quelle nennen oder als eigene Formulierung gekennzeichnet sein.
Text aus dem Schulbuch oder aus den Lösungen der Maturafragen MUST NOT übernommen werden.

#### Scenario: Definition nach einer Norm
- **WHEN** eine Definition auf einer Norm oder einer offiziellen Dokumentation beruht
- **THEN** nennt der Begriff diese Quelle mit Verweis

#### Scenario: Quelle fehlt
- **WHEN** ein freigegebener Begriff keine Angabe zur Herkunft trägt
- **THEN** schlägt die Prüfung fehl

### Requirement: Begriffe sind mit dem Stoffkatalog verbunden
Jeder Begriff SHALL in mindestens einem Eintrag des Stoffkatalogs vorkommen. Von der
Definition SHALL der Weg zum Eintrag führen und umgekehrt.

#### Scenario: Vom Begriff zum Stoff
- **WHEN** ein Schüler die Definition von „Specification“ liest
- **THEN** führt ein Verweis zu dem Eintrag, der die Themen je Jahrgang nennt

#### Scenario: Begriff ohne Eintrag
- **WHEN** ein Begriff in keinem Eintrag des Stoffkatalogs vorkommt
- **THEN** schlägt die Prüfung fehl und nennt den Begriff

### Requirement: Begriffspaare der Module widersprechen den Definitionen nicht
Nennt der Terminologie-Abschnitt eines Moduls einen aufgenommenen Begriff, SHALL seine
Übersetzung eine der eingetragenen Benennungen sein.

#### Scenario: Abweichende Übersetzung
- **WHEN** ein Modul einen aufgenommenen Begriff mit einem Wort übersetzt, das dort nicht
  als Benennung eingetragen ist
- **THEN** schlägt die Prüfung fehl und nennt Modul, Begriff und beide Übersetzungen

#### Scenario: Begriff ist nicht aufgenommen
- **WHEN** ein Modul ein Begriffspaar nennt, das keine maßgebliche Definition hat
- **THEN** beanstandet die Prüfung nichts

### Requirement: Begriffe sind dauerhaft adressierbar
Jeder Begriff SHALL eine eindeutige, unveränderliche ID tragen und auf der Site unter einer
daraus gebildeten Sprungmarke erreichbar sein.

#### Scenario: Lecture Notes verweisen auf eine Definition
- **WHEN** die Benennung eines Begriffs geändert wird
- **THEN** funktionieren bestehende Verweise auf den Begriff weiter
