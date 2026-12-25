# Lesson „Schätzhygiene“ streichen

## Why

Der Lehrende hält `governance-estimation-hygiene` (L15) für zu inhaltsleer für eine eigene
Theorie-Stunde. Mit KI-Agenten verliert das Schätzen des Programmieraufwands zudem an
Gewicht. Brauchbar bleiben wenige Aussagen, die Meilensteinplanung und Prognose brauchen.
Das Modul ist noch nicht unterrichtet (fehlt in `taught.yaml`), der Schnitt ist jetzt also
ohne Folgen für die Klasse möglich.

## What Changes

- **Modul entfällt:** `governance-estimation-hygiene` wird aus `curriculum.yaml` und
  `catalogue.yaml` entfernt, das Modulverzeichnis gelöscht. Es wird nicht in einen anderen
  Jahrgang verschoben.
- **Aussagen wandern:**
  - nach `governance-milestones`: Schätzung als Bandbreite mit benannter Annahme und Datum,
    an dem die Unsicherheit kleiner wird; Schätzung und Zusage sind verschiedene Dinge, bei
    festem Termin ist der Umfang verhandelbar.
  - nach `review-milestone-2`: Prognose aus dem gemessenen Durchsatz statt neuer Schätzung,
    Spike bei fehlender Erfahrung; Anlässe für eine neue Prognose.
- **Fragen wandern mit:** ausgewählte Fragen gehen in die `questions.adoc` dieser beiden
  Module, die übrigen entfallen.
- **Nummerierung:** Die Theorie L16 bis L25 rückt eine Lesson vor (L16 → L15 … L25 → L24),
  die Leistungsfeststellung bleibt L26. Budget Theorie 26 → 25, Block governance 9 → 8.
  Theorieslot L25 ist frei.
- **Verweise:** `governance-milestones` setzt `governance-project-charter` statt des
  gestrichenen Moduls voraus. Verweise in `governance-milestones`, `review-milestone-2` und
  `review-milestone-3` werden angepasst.

## Capabilities

### New Capabilities

Keine.

### Modified Capabilities

Keine. Die Anforderungen an Stoffkatalog und Begriffsbestimmungen bleiben gleich; geändert
werden nur Inhalte und das Curriculum-Modell. Die Change setzt deshalb `skip_specs: true`.

## Impact

- `curriculum.yaml`, `catalogue.yaml`, Module `governance-milestones`, `review-milestone-2`,
  `review-milestone-3`; Modulverzeichnis `governance-estimation-hygiene` entfällt.
- Generiertes (Mindmap, Navigation, UE-Übersicht, Fragenkatalog) wird neu erzeugt.
- Die Site-Adresse des Moduls und seine Fragenadressen führen danach ins Leere. Das Modul
  war nicht unterrichtet und ist in keinen Lecture Notes verlinkt.
- Lecture Notes 3IHIF (eigenes Repo): Die geplanten Theorie-Nummern ab L16 verschieben sich
  um eins und werden danach neu erzeugt.
