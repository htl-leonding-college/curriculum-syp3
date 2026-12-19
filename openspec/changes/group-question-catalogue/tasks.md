# Tasks

Gepusht wird in jedem Repository erst nach ausdrücklicher Freigabe.

## 1. Vorbereitung

- [x] 1.1 Zuordnung in `zuordnung.md` mit dem Lehrenden klären; fertig, wenn kein Hinweis mehr mit „?“ beginnt und die sechs Punkte entschieden sind
- [ ] 1.2 Pull Request 4 des Fragenkatalogs nach Entscheidung des Lehrenden übernehmen oder schließen; fertig, wenn er nicht mehr offen ist, und neue Fragen daraus in `zuordnung.md` stehen
- [x] 1.3 Liste der heutigen Adressen aus der veröffentlichten Seite sichern; geprüft durch 93 Einträge (10 Abschnitte, 83 Fragen)

## 2. Quiz liest die neue Gliederung (`htl-quiz`)

- [x] 2.1 Change `group-question-sources` in `htl-quiz` anlegen mit den Anforderungen zu Gruppen, öffentlichen Fragen und Export; geprüft mit `openspec validate --strict`
- [x] 2.2 `extract_fragenkatalog.py` um Kennung, Gruppe, Thema und Matura umstellen; Tests decken mehrere Badges je Überschrift und fehlende Kennungen ab
- [x] 2.3 Themen ohne Modul in der Zuordnungsdatei zulassen und in `topics.json` ausgeben; geprüft durch einen Lauf, dessen Ergebnis `prerequisites-shell` enthält und das Schema erfüllt

## 3. Fragenkatalog umbauen (`fragenkatalog`)

- [x] 3.1 Prüfskript mit Tests für jede Regel der Spec schreiben und vor dem Build in der Pipeline ausführen; geprüft durch absichtlich falsche Beispiele
- [x] 3.2 Feste Kennungen für alle Fragen und Abschnitte setzen, Gliederung noch unverändert; geprüft durch identische Adressen vor und nach dem Build
- [x] 3.3 Fragen nach `zuordnung.md` in Gruppen verschieben, Maturanummern setzen, leere UML-Überschriften ersetzen; geprüft durch gleiche Anzahl, unveränderte Texte und vorhandene Adressen
- [x] 3.4 Filter für Stufe und Matura neu schreiben; geprüft im Browser mit jeder Auswahl
- [x] 3.5 Links zu den Fragen der Curriculum-Module setzen, für den 5. Jahrgang zum Stoffkatalog; geprüft durch Abruf aller Links
- [x] 3.6 Fehler aus `zuordnung.md` beheben und Lösungen für die SYP-Fragen ohne Lösung schreiben; Befehle in einem Wegwerf-Container ausgeführt
- [x] 3.7 README um Gruppen, Kennungen und das Anlegen einer Frage ergänzen; geprüft, indem eine Frage genau nach dieser Anleitung angelegt wird

## 4. Voraussetzungen

- [x] 4.1 Die 15 Shell-Fragen mit Lösung für Linux und macOS schreiben; Befehle unter Linux ausgeführt, Unterschiede zu macOS aus der Dokumentation belegt
- [ ] 4.2 Fragen vom Lehrenden durchsehen lassen und veröffentlichen; geprüft durch grüne Pipeline und Stichproben auf der Seite

## 5. Quiz auf die Kennungen umstellen (`htl-quiz`)

- [ ] 5.1 Zuordnungsdatei auf Kennungen umschreiben und Korrekturen übernehmen; geprüft mit `check_mapping.py`, danach vom Lehrenden bestätigt
- [x] 5.2 Auswahl der Gruppen beim Sammeln des Materials einbauen; Test zeigt, dass eine Kubernetes-Frage des 4. Jahrgangs nicht in den Vorrat des 3. Jahrgangs kommt
- [x] 5.3 Skill-Text anpassen: Shell nicht mehr übergehen, nur öffentliche Fragen, unverändert; geprüft durch Sammeln des Materials für `prerequisites-shell`
- [ ] 5.4 Probelauf für `prerequisites-shell`; geprüft mit `check_pool.py` und Durchsicht durch den Lehrenden

## 6. Vom Quiz in den Katalog (`htl-quiz`)

- [x] 6.1 Export aller Fragen in der Verwaltung; geprüft im Browser
- [x] 6.2 Fragen ohne öffentliche Quelle und veränderte Curriculum-Fragen beim Prüfen des Vorrats ablehnen; geprüft durch Tests und einen Probelauf mit echten Daten
- [x] 6.3 Entwurf für den Katalog aus dem Export erzeugen; Tests decken den Filter nach Quelle, bereits übernommene Fragen und den Abbruch bei Bewertungsangaben ab
- [ ] 6.4 Alle Fragen, die es nur im Quiz gibt, in den Katalog übernehmen; geprüft durch die Fragen auf der Seite und eine leere Vorschlagsliste

## 7. Curriculum anpassen (`curriculum-syp3`)

- [x] 7.1 Verweise auf den Fragenkatalog in `catalogue.yaml` um Voraussetzungen und Kubernetes im 3. Jahrgang ergänzen; geprüft mit `tools/check-curriculum.py` und Abruf der Links
- [x] 7.2 Bei P8 in `setup-curriculum-repository/design.md` vermerken, was dieser Change ablöst; geprüft durch den Verweis auf diesen Change
- [ ] 7.3 Alle Links zwischen Curriculum, Fragenkatalog und Testvorbereitung der 5AHITM online abrufen; keiner führt ins Leere

## Workflow follow-up

- Change archivieren, sobald beide anderen Repositories veröffentlicht sind.
