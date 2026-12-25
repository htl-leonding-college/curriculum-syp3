# Design

## Context

Vorbild ist die Verschiebung von `governance-weighted-scoring` nach SYP4 (Oktober 2026):
Theorie rückte vor, Budget sank, ein Slot wurde frei. Anders als damals wird das Modul hier
nicht verschoben, sondern gestrichen. Der Lehrende hat entschieden: einzelne Aussagen in
andere Themen übernehmen, die Lesson selbst entfällt.

## Goals / Non-Goals

**Goals:** eine Theorie-Stunde frei machen; die drei tragfähigen Gedanken (Bandbreite mit
Annahme, Schätzung ≠ Zusage, Prognose aus Durchsatz mit Anlässen zur Neuprognose) dort
unterbringen, wo sie gebraucht werden; Prüfung grün.

**Non-Goals:** keine neue Lesson in den freien Slot; keine Weiterleitung der alten Adresse;
keine Änderung an den Anforderungen von Stoffkatalog oder Fragenkatalog.

## Decisions

1. **Streichen statt verschieben.** Kein `taught_in: jg4/jg5`: der Lehrende hält den Inhalt
   für zu dünn für eine eigene Stunde, auch später.
2. **Zielorte der Inhalte.**
   - `governance-milestones`, Abschnitt „Writing one that can be checked“ bzw. neuer kurzer
     Abschnitt „Expected dates“: Tabelle „Useless / Usable“ (gekürzt auf zwei Zeilen) und
     Tabelle „Estimate / Commitment“ mit der Regel, dass bei festem Termin der Umfang
     verhandelt wird. Ersetzt den Verweis „where the expected dates come from“.
   - `review-milestone-2`, Abschnitt „What is presented“ (Prognose): Durchsatz aus
     `archive/` statt Schätzung, Spike mit festem Budget, Liste der Anlässe zur
     Neuprognose. Ersetzt den Verweis „where the forecast numbers come from“.
   - `review-milestone-3`: Verweis „where the ranges come from“ zeigt auf
     `governance-milestones`.
   - Je Zielmodul höchstens ein neues Lernziel, damit die Outcome-Kopplung der Prüfung hält.
3. **Fragen.** Übernommen werden: „How should an estimate be phrased?“ und „What is the
   difference between an estimate and a commitment?“ → `governance-milestones`; „How do you
   forecast with your own measured throughput?“ und „When do you re-estimate …?“ →
   `review-milestone-2`. Entfallen: „Why are software estimates systematically too low?“ und
   „Somebody asks you to lower your estimate“. Übungen entfallen ganz.
4. **Nummerierung.** Theorie L16 bis L25 rückt auf L15 bis L24. Die Leistungsfeststellung
   (`assessment-written-and-oral`) bleibt L26, weil sie in der Reservezone L26–L30 liegen
   soll; frei wird damit L25. `meta.budget.theorie` 26 → 25,
   `budget_je_block.governance` 9 → 8; Kommentar in `curriculum.yaml` nennt den Grund.
5. **Katalog.** Eintrag `project-planning` verliert das Thema; der `missing`-Text bleibt.

## Risks / Trade-offs

- **Alte Adressen ins Leere.** Akzeptiert: nicht unterrichtet, nicht verlinkt. Die
  Anforderung „Fragen sind dauerhaft adressierbar“ betrifft verschobene, nicht gestrichene
  Fragen.
- **Matura-Nummern 8 und 9** hängen am Eintrag `project-planning`; der behält
  `governance-milestones` und `bridge-progress-and-milestones`, die Zuordnung bleibt erfüllt.
- **Laufende Changes** (`define-syp3-curriculum`, `group-question-catalogue`) nennen das
  Modul nur in Texten; sie werden nicht umgeschrieben, nur `define-syp3-curriculum/tasks.md`
  Zeile 4 erhält einen Hinweis.

## Open Questions

- Entschieden (Lehrender, 2026-12-25): der freie Theorieslot bleibt Reserve. Bei der
  Umsetzung zeigte sich, dass L26 in der Reservezone liegt; frei ist deshalb L25, nicht L26.
