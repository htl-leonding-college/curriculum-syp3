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
| `fragenkatalog` | veröffentlicht, 94 Fragen; GitHub-Classroom-Fragen entfernt. Die Prüfung vor dem Build (`f2de24d`) ist gepusht; sie läuft erstmals bei der nächsten Änderung in `asciidocs/` oder `tools/` |
| `htl-quiz` | Pull Request 4 am 2026-12-19 übernommen, Build erfolgreich |
| `curriculum-syp3` | bis `de04dbd` gepusht |

## Offen

- 5.4 Lehrender gibt die 17 übersetzten Shell-Fragen im Quiz frei (`htl-quiz/.cache/generate-pool/`)
- 6.4 Alle Fragen, die es nur im Quiz gibt, in den Katalog; der Export-Knopf ist in `main`, Datei kommt vom Lehrenden
- danach oben im Fragenkatalog dazuschreiben, dass das Quiz genau diese Fragen stellt (Entscheidung 6a)
- 7.3 Links online prüfen

## Wichtig

- Kennungen im Fragenkatalog (`[#...]`) ändern sich nie; `tools/anchors.txt` schützt die alten.
- Bewertungsschlüssel und Punkte des Quiz kommen in kein öffentliches Repository.
- Auf der Platte sind nur etwa 1 bis 2 GB frei; große Docker-Images passen nicht.
