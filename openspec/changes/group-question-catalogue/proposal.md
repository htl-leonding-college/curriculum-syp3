# Fragenkatalog nach Jahrgängen, als Quelle für das Quiz

## Why

Der Fragenkatalog ist nach Technik gegliedert. Ein Schüler sieht nicht, was er in welchem
Jahrgang können muss, und die Voraussetzungen für den SYP-Unterricht, etwa einfache
Shell-Befehle, stehen nirgends. Das HTL-Quiz übergeht diese Fragen deshalb ganz. Fragen, die
nur im Quiz stehen, kommen umgekehrt nie in den Katalog.

## What Changes

- **Gruppen.** Der Katalog gliedert sich in Voraussetzungen, 3., 4. und 5. Jahrgang. Jede
  Frage steht in genau einer Gruppe: dort, wo man die Antwort zum ersten Mal braucht.
- **Matura als Kennzeichen.** Eine Frage kann die Nummern der Maturafragen tragen, zu denen
  sie gehört. Wie bisher stehen nur die Nummern öffentlich.
- **Stufen bleiben.** Foundation und Advanced sind weiterhin die Schwierigkeit innerhalb
  der Gruppe.
- **Voraussetzungen.** Etwa 15 neue Fragen mit Lösung zu einfachen Shell-Befehlen.
- **Feste Kennungen.** Jede Frage erhält eine Kennung, die sich beim Verschieben und
  Umbenennen nicht ändert. Bestehende Adressen funktionieren weiter.
- **Verweise ins Curriculum.** Die 310 Fragen des Curriculums bleiben in ihren Modulen; der
  Katalog verlinkt sie beim passenden Thema.
- **Katalog → Quiz.** Das Quiz wählt seine Fragen nach Gruppe und stellt nur öffentliche
  Fragen, unverändert. Wer alle Fragen beantworten kann, besteht das Quiz; es sind so viele
  (rund 390), dass man dafür den Stoff können muss. Bewertungsschlüssel und Punkte bleiben
  im privaten Quiz.
- **Quiz → Katalog.** Alle Fragen, die es bisher nur im Quiz gibt, kommen in den Katalog, auch
  noch nicht verwendete.

Die Zuordnung der 83 bestehenden Fragen liegt in `zuordnung.md` und ist vor der Umsetzung
zu bestätigen.

### Nicht Teil dieses Changes

- Neue Fragen für den 4. und 5. Jahrgang. Diese Gruppen zeigen vorerst, was schon da ist.
- Eine Auswertung, welche Maturafragen noch ohne Übungsfrage sind.
- Das Kapitel „Agentisches Programmieren“; es bleibt als eigene Seite verlinkt.

## Entscheidungen des Lehrenden (2026-12-19)

- Das Quiz stellt nur öffentliche Fragen, unverändert; Bewertungsschlüssel und Punkte bleiben
  privat. (Ersetzt die erste Entscheidung vom selben Tag, die Fragen umzuformulieren.)
- Aus dem Quiz kommen alle Fragen, die im Katalog fehlen, auch noch nicht verwendete.
- Die Fragen des Curriculums bleiben in den Modulen, Katalog und Quiz lesen sie dort.
- Eine Gruppe je Frage, Matura als Kennzeichen, Foundation und Advanced bleiben, die
  Voraussetzungen umfassen nur die Shell.
- Damit ist **P8 aus `setup-curriculum-repository` teilweise abgelöst**: Der Fragenkatalog
  bleibt weiterhin ein eigenes Repository und wird nicht migriert, er wird aber umgebaut.
  Die Zusage stabiler Adressen gilt weiter.

## Capabilities

### New Capabilities

- `curriculum/fragenkatalog`: Gliederung der Übungsfragen nach Voraussetzungen und
  Jahrgängen, ihre Kennzeichen und Kennungen sowie der Austausch mit dem Quiz

### Modified Capabilities

Keine. `curriculum/stoffkatalog` und `curriculum/begriffsbestimmungen` bleiben unverändert.

## Impact

- **`fragenkatalog`** (öffentlich): Gliederung von `index.adoc`, Filter der Seite, neue
  Prüfung vor dem Build, neue Shell-Fragen
- **`htl-quiz`** (privat): Skill `generate-pool` samt Zuordnungsdatei, Export aller Fragen,
  neuer Skill `publish-questions`. Die Anforderungen dazu kommen in
  einen eigenen Change in jenem Repository.
- **`curriculum-syp3`**: Verweise in `catalogue.yaml`, Vermerk bei P8
- **Andere Lehrende** nutzen den Fragenkatalog ebenfalls; für sie ändert sich die
  Reihenfolge, nicht die Adresse.
