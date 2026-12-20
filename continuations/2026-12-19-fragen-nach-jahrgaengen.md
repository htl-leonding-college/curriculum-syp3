# Weiter mit: Fragenkatalog nach Jahrgängen, Quelle für das Quiz

Stand 2026-12-20. Der Stand davor und die Arbeitsweise stehen in
`2026-12-18-ssh-tutorial-und-cicd.md`.

## Worum es geht

Change `openspec/changes/group-question-catalogue` (Proposal, Design F1 bis F10, `zuordnung.md`).
Der Fragenkatalog gliedert sich in Voraussetzungen, 3., 4. und 5. Jahrgang; das HTL-Quiz holt
seine Fragen von dort. Das Quiz stellt **nur öffentliche Fragen, unverändert** (Entscheidung vom
2026-12-19): Die Schüler sollen alle Fragen lernen können, die Menge macht die Schwierigkeit.

## Stand je Repository (2026-12-20)

| Repository | Stand |
|---|---|
| `fragenkatalog` | online 94 Fragen; lokal `057f057` mit 165 Fragen, vier neuen Themen und dem Hinweis auf das Quiz, nicht gepusht |
| `htl-quiz` | Pull Request 4 übernommen; lokal Branch `agent/publish-quiz-questions` (Zuordnung, zwei Übersichtsbilder in `documentation/`), nicht gepusht |
| `curriculum-syp3` | bis `de04dbd` gepusht; lokal diese Notiz und die Berichtigung zu Leerzeilen in `asciidoctor-basics` |

## Offen

- 5.4 Lehrender gibt die 17 übersetzten Shell-Fragen im Quiz frei, ebenso 55 Fragen mit Stand `pending`, die jetzt im Katalog stehen
- `pool-networks.json` (3 Fragen) ist noch nicht im Quiz
- Im Quiz ändern: `docker-images-t01` löschen, `asciidoctor-basics-g01` auf Listen umschreiben, PlantUML in `uml-class-object-g02` (jede Klammer in eine eigene Zeile)
- 6.4 nach dem Pushen: Seite prüfen, neuer Export, Vorschlagsliste muss leer sein
- 7.3 Links online prüfen, danach den Change archivieren

## Wichtig

- Kennungen im Fragenkatalog (`[#...]`) ändern sich nie; `tools/anchors.txt` schützt die alten.
- Bewertungsschlüssel und Punkte des Quiz kommen in kein öffentliches Repository.
- Auf der Platte sind nur etwa 1 bis 2 GB frei; große Docker-Images passen nicht.
