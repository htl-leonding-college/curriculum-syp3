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
| `fragenkatalog` | online (`51d1fd1`) mit 165 Fragen, vier neuen Themen und dem Hinweis auf das Quiz |
| `htl-quiz` | Pull Request 9 übernommen; Aufgabe 1.7 lokal auf `agent/question-sources-notes` abgehakt |
| `curriculum-syp3` | bis `d1725ed` gepusht |

## Offen

Export vom 2026-12-20: 242 Fragen, alle freigegeben. Keine steht nur im Quiz (`candidates.py`: 0).

- Von den 122 Quizfragen mit Quelle im Curriculum ist nur eine wörtlich gleich. Die anderen sind
  älter als die Entscheidung „unverändert“: gleicher Inhalt, meist genauer oder als Beispiel
  gestellt. `candidates.py` vergleicht den Text nicht.
- Entscheidung 2026-12-20: Fragen mit einer anderen Aufgabe kommen in den Fragenkatalog, die nur
  genauer gestellten bleiben. Der Hinweis im Katalog ist angepasst und online (`51d1fd1`).
- Vergleich: Alle 121 lassen sich mit den Antworten im Curriculum lösen, 31 stellen eine andere
  Aufgabe. Entwurf in `htl-quiz/.cache/publish-questions/` (`draft-wording.json`,
  `fragen-entwurf-2.html`), noch nicht eingefügt, wartet auf die Durchsicht des Lehrenden.
- Falsche Nummer in der Quelle: `asciidoctor-basics-c4`, `-c5`, `-c6` gehören zu #3, #4, #5.

## Wichtig

- Kennungen im Fragenkatalog (`[#...]`) ändern sich nie; `tools/anchors.txt` schützt die alten.
- Bewertungsschlüssel und Punkte des Quiz kommen in kein öffentliches Repository.
- Auf der Platte sind nur etwa 1 bis 2 GB frei; große Docker-Images passen nicht.
