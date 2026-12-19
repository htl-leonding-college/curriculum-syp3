# Weiter mit: Fragenkatalog nach Jahrgängen, Quelle für das Quiz

Stand 2026-12-19. Der Stand davor und die Arbeitsweise stehen in
`2026-12-18-ssh-tutorial-und-cicd.md`.

## Worum es geht

Change `openspec/changes/group-question-catalogue` (Proposal, Design F1 bis F10, `zuordnung.md`).
Der Fragenkatalog gliedert sich in Voraussetzungen, 3., 4. und 5. Jahrgang; das HTL-Quiz holt
seine Fragen von dort. Das Quiz stellt **nur öffentliche Fragen, unverändert** (Entscheidung vom
2026-12-19): Die Schüler sollen alle Fragen lernen können, die Menge macht die Schwierigkeit.

## Stand je Repository

| Repository | Stand |
|---|---|
| `fragenkatalog` | veröffentlicht, 94 Fragen; GitHub-Classroom-Fragen entfernt. Lokal offen: Commit `ci: check the catalogue before the build`, dem `gh`-Login fehlt das Recht `workflow` |
| `htl-quiz` | Pull Request 4 (`agent/question-groups`), merged der Lehrende |
| `curriculum-syp3` | `c6d4c9f` gepusht, spätere Commits lokal |

## Offen

- 5.4 Lehrender gibt die 17 übersetzten Shell-Fragen im Quiz frei (`htl-quiz/.cache/generate-pool/`)
- 6.4 Alle Fragen, die es nur im Quiz gibt, in den Katalog; der Export-Knopf kommt mit Pull Request 4
- danach oben im Fragenkatalog dazuschreiben, dass das Quiz genau diese Fragen stellt (Entscheidung 6a)
- 7.3 Links online prüfen

## Wichtig

- Kennungen im Fragenkatalog (`[#...]`) ändern sich nie; `tools/anchors.txt` schützt die alten.
- Bewertungsschlüssel und Punkte des Quiz kommen in kein öffentliches Repository.
- Auf der Platte sind nur etwa 1 bis 2 GB frei; große Docker-Images passen nicht.
