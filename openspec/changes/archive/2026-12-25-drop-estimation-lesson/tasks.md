# Tasks

## 1. Inhalte übernehmen

- [x] 1.1 `governance-milestones/index.adoc`: Bandbreite mit Annahme und Datum sowie Tabelle „Estimate / Commitment“ mit der Umfangsregel einfügen, Verweis unter „Further reading“ ersetzen; prüfen: `asciidoctor` rendert das Modul ohne Warnung
- [x] 1.2 `governance-milestones/questions.adoc`: Fragen „How should an estimate be phrased?“ und „What is the difference between an estimate and a commitment?“ mit Lösung übernehmen, `covers:` auf ein vorhandenes oder ein neues Lernziel setzen; prüfen: Outcome-Kopplung in `tools/check-curriculum.py` grün
- [x] 1.3 `review-milestone-2/index.adoc` und `questions.adoc`: Prognose aus Durchsatz, Spike, Anlässe zur Neuprognose sowie die zwei zugehörigen Fragen übernehmen, Verweis ersetzen; prüfen: Modul rendert, Prüfung grün
- [x] 1.4 `review-milestone-3/index.adoc`: Verweis „where the ranges come from“ auf `governance-milestones` umstellen; prüfen: `grep -rn estimation-hygiene modules` liefert nur noch das zu löschende Modul

## 2. Modul streichen und Modell anpassen

- [x] 2.1 `curriculum.yaml`: Eintrag `governance-estimation-hygiene` entfernen, `governance-milestones.requires` auf `[governance-project-charter]` setzen; prüfen: keine Referenz mehr in `curriculum.yaml`
- [x] 2.2 `curriculum.yaml`: Theorie L16–L25 auf L15–L24 umnummerieren (Leistungsfeststellung bleibt L26), `budget.theorie` 26 → 25, `budget_je_block.governance` 9 → 8, Kommentar mit Grund und „L25 ist frei“; prüfen: Slot- und Budgetprüfung grün
- [x] 2.3 `catalogue.yaml`: Thema aus Eintrag `project-planning` entfernen; prüfen: Katalogprüfung grün, Matura 8 und 9 weiter zugeordnet
- [x] 2.4 Verzeichnis `modules/governance-estimation-hygiene/` löschen; prüfen: `tools/check-curriculum.py` und `pytest tools/tests` grün (in der venv mit `tools/requirements-dev.txt`)
- [x] 2.5 `openspec/changes/define-syp3-curriculum/tasks.md` Zeile 4: Hinweis, dass das Modul mit `drop-estimation-lesson` gestrichen wurde; prüfen: Datei sagt es

## 3. Integration

- [x] 3.1 `./local-convert.sh` bauen; prüfen: Mindmap, Navigation, UE-Übersicht und Fragenkatalog enthalten das Modul nicht mehr, L15 ist `governance-milestones`, `tools/link-report.py` meldet keine neuen toten internen Links

## Workflow follow-up

- Nach Freigabe durch den Lehrenden committen und pushen, Site veröffentlichen.
- Lecture Notes 3IHIF: Plan ab 2027-01-12 mit den neuen Theorie-Nummern neu erzeugen.
- Change archivieren.
