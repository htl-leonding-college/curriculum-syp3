# Weiter mit: Fragenkatalog nach Jahrgängen, Quelle für das Quiz

Stand 2026-12-19. Der Stand davor und die Arbeitsweise stehen in
`2026-12-18-ssh-tutorial-und-cicd.md`.

## Worum es geht

Change `openspec/changes/group-question-catalogue` (Proposal, Design F1 bis F10, `zuordnung.md`).
Der Fragenkatalog gliedert sich in Voraussetzungen, 3., 4. und 5. Jahrgang; das HTL-Quiz holt
seine Fragen von dort. Das Quiz stellt **nur öffentliche Fragen, unverändert** (Entscheidung vom
2026-12-19): Die Schüler sollen alle Fragen lernen können, die Menge macht die Schwierigkeit.

## Stand je Repository

| Repository | Branch | Stand |
|---|---|---|
| `fragenkatalog` | `main` | umgebaut, 96 Fragen, lokal committet |
| `htl-quiz` | `agent/question-groups` | Skills, Prüfung auf öffentliche Fragen, Export aller Fragen; lokal committet, dort nie direkt auf `main` |
| `curriculum-syp3` | `main` | Verweise und Planung, lokal committet |

**Reihenfolge beim Veröffentlichen:** zuerst `fragenkatalog`, dann der Pull Request in `htl-quiz`,
dann `curriculum-syp3`. Pull Request 4 im Fragenkatalog ist in `main` gemergt und schließt sich
beim Push von selbst.

## Offen

- 4.2 Lehrender sieht die Shell-Fragen durch, dann Push
- 5.1 Zuordnung in `htl-quiz/content/fragenkatalog-mapping.json` bestätigen (`"confirmed": true`)
- 5.4 Probelauf für `prerequisites-shell`
- 6.4 Alle Fragen, die es nur im Quiz gibt, in den Katalog; Export kommt vom Lehrenden, geht erst nach dem Merge in `htl-quiz`
- 7.3 alle Links online prüfen

## Wichtig

- Kennungen im Fragenkatalog (`[#...]`) ändern sich nie; `tools/anchors.txt` schützt die alten.
- Bewertungsschlüssel und Punkte des Quiz kommen in kein öffentliches Repository.
- Auf der Platte sind nur etwa 1 bis 2 GB frei; große Docker-Images passen nicht.
