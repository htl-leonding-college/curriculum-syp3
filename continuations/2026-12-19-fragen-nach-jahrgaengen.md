# Erledigt: Fragenkatalog nach Jahrgängen, Quelle für das Quiz

Stand 2026-12-29. Der Stand davor und die Arbeitsweise stehen in
`2026-12-18-ssh-tutorial-und-cicd.md`.

## Worum es ging

Change `group-question-catalogue`, archiviert als
`openspec/changes/archive/2026-12-29-group-question-catalogue` (Proposal, Design F1 bis F10,
`zuordnung.md`); die Anforderungen stehen jetzt in `openspec/specs/curriculum/fragenkatalog`.
Der Fragenkatalog gliedert sich in Voraussetzungen, 3., 4. und 5. Jahrgang; das HTL-Quiz holt
seine Fragen von dort. Das Quiz stellt **nur öffentliche Fragen** (Entscheidung vom
2026-12-19): Die Schüler sollen alle Fragen lernen können, die Menge macht die Schwierigkeit.

## Stand je Repository (2026-12-29)

| Repository | Stand |
|---|---|
| `fragenkatalog` | online (`8a3e2b7`) mit 196 Fragen, darunter die 31 aus dem Quiz mit anderer Aufgabe |
| `htl-quiz` | `group-question-sources` archiviert (PR 11); Zuordnung der 31 Fragen in PR 12, wartet auf Merge |
| `curriculum-syp3` | Change archiviert und gepusht |

## Ergebnis

- Von den 122 Quizfragen mit Quelle im Curriculum ist nur eine wörtlich gleich. Alle lassen sich
  mit den Antworten im Curriculum lösen. 31 stellen eine andere Aufgabe und stehen jetzt im
  Fragenkatalog, die übrigen 90 sind nur genauer gestellt und bleiben (Nachtrag zu F9).
- Der Hinweis im Katalog sagt, dass das Quiz manche Fragen genauer oder mit Beispiel stellt.
- Falsche Nummer in der Quelle: `asciidoctor-basics-c4`, `-c5`, `-c6` gehören zu #3, #4, #5.

## Wichtig

- Kennungen im Fragenkatalog (`[#...]`) ändern sich nie; `tools/anchors.txt` schützt die alten.
- Bewertungsschlüssel und Punkte des Quiz kommen in kein öffentliches Repository.
- Auf der Platte sind nur etwa 1 bis 2 GB frei; große Docker-Images passen nicht.
