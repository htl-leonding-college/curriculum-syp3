# Design

## Context

Motivation und Entscheidungen stehen in `proposal.md`, die Anforderungen in
`specs/curriculum/fragenkatalog/spec.md`. Für den Entwurf zählt, was schon da ist:

- Der Fragenkatalog ist eine einzige AsciiDoc-Datei: `==` für das Thema, `===` für die Frage,
  die Stufe als Badge am Ende der Überschrift. Es gibt keine Prüfung vor dem Build.
- Die Adressen entstehen aus der Überschrift **samt Badge**, etwa `_cherry_picking_foundation`.
  Wer die Stufe ändert, ändert heute die Adresse.
- Der Filter der Seite (`docinfo.html`) kennt nur die Stufe und blendet Abschnitte der Ebenen
  `sect2` bis `sect4` nach dem ersten gefundenen Badge aus. Mit einer Ebene mehr würde er
  ganze Themen ausblenden.
- Im Quiz liest `generate-pool` den Katalog. Der Schlüssel einer Frage ist
  `<abschnitt>/<titel>`; `content/fragenkatalog-mapping.json` ordnet ihn einem Thema des
  Curriculums zu oder übergeht ihn mit Begründung. Jede Umgliederung macht die Schlüssel
  ungültig.
- Das Quiz kennt Themen nur als `slug`, Titel und Art; sie kommen als `topics.json` vom
  Skill. Der Server muss Gruppen nicht kennen.
- Die Datenbank merkt sich je Frage, ob sie verwendet wurde. Beim Zuteilen kommen
  unverwendete zuerst, verwendete danach wieder. Für einen öffentlichen Vorrat passt das.

## Goals / Non-Goals

**Goals:**

- Der Katalog bleibt eine Datei, die man von Hand pflegt.
- Gruppe, Stufe, Matura und Kennung stehen bei der Frage und sonst nirgends.
- Server und Datenbank des Quiz bleiben unverändert.

**Non-Goals:**

- Keine gemeinsame Datenbank für alle Fragen und keine Erzeugung des Katalogs aus YAML.
- Keine Übersetzung des Katalogs; er bleibt deutsch, Curriculum und Quiz bleiben englisch.

## Decisions

### F1 — Die Gruppe ist die oberste Ebene der Gliederung

```
== 3. Jahrgang
=== Git
[#_cherry_picking_foundation]
==== Cherry Picking [.badge.foundation]#Foundation# [.badge.matura]#Matura 28#
```

Die Gruppe ergibt sich aus der Stelle im Dokument. Eine Frage kann dadurch nicht in zwei
Gruppen stehen, und das Inhaltsverzeichnis zeigt die Jahrgänge.

*Alternative:* Gliederung nach Technik behalten und die Gruppe als Badge führen. Verworfen:
Der Schüler müsste erst filtern, um seinen Jahrgang zu sehen, und eine vergessene Gruppe
fiele nicht auf.

### F2 — Kennung ist die heutige Adresse, ausdrücklich gesetzt

Jede bestehende Frage erhält ihre heutige automatische Adresse als feste ID. Damit bleiben
alle Links gültig, und es gibt nur eine Kennung statt einer alten und einer neuen. Dass
darin `_foundation` vorkommt, ist ein Schönheitsfehler ohne Bedeutung. Neue Fragen erhalten
kurze IDs wie `shell-umleiten`.

Auch die bisherigen Abschnitte behalten ihre Adresse. Wird ein Thema geteilt, bekommt sie
der Teil, auf den heute verwiesen wird: `_kubernetes` der 4. Jahrgang (so in
`catalogue.yaml`), `_shell_netzwerke` der Abschnitt „Netzwerk und Server“ im 3. Jahrgang.

*Alternative:* kurze neue IDs für alle und die alten als zusätzliche Sprungmarken. Verworfen:
83-mal zwei Kennungen im Quelltext, von denen eine nur aus Höflichkeit dasteht.

### F3 — Eine kleine Prüfung im Fragenkatalog

Ein Python-Skript ohne Abhängigkeiten läuft vor dem Build. Es prüft Kennung, Stufe, Gruppe,
Maturanummer und die Liste der zugesagten Adressen und meldet fehlende Lösungen. Die Liste
der Adressen wird einmal aus der heutigen Seite gewonnen und liegt als Datei daneben.

### F4 — Maturanummern werden vorgeschlagen und dann fest eingetragen

Der Vorschlag kommt über das Thema aus `catalogue.yaml`. Eingetragen wird von Hand, weil die
Ableitung nur für das Thema stimmt und der Lehrende einzelne Fragen ausnehmen kann. Die
Prüfung kennt nur die höchste gültige Nummer.

*Alternative:* bei jedem Build aus `catalogue.yaml` ableiten. Verworfen: Der Fragenkatalog
hinge dann vom Curriculum-Repository ab.

### F5 — Der Filter wird neu geschrieben

Er arbeitet auf Fragen statt auf Abschnitten: Stufe und Matura blenden Fragen aus, Themen
ohne sichtbare Frage verschwinden mit. Für die Gruppen genügt das Inhaltsverzeichnis.

### F6 — Das Quiz liest die Kennung statt Abschnitt und Titel

`extract_fragenkatalog.py` liefert Kennung, Gruppe, Thema, Stufe, Matura, Text und Lösung.
Die Zuordnungsdatei wird einmalig umgeschrieben: alter Schlüssel auf neue Kennung, mit den
Korrekturen aus `zuordnung.md`. Danach übersteht sie jede Umgliederung.

Die Gruppe entscheidet, ob eine Frage in den Vorrat kommt. Voreingestellt sind
Voraussetzungen und 3. Jahrgang.

### F7 — Themen ohne Modul stehen in der Zuordnungsdatei

Das Quiz braucht für die Shell-Fragen ein Thema, das es im Curriculum nicht gibt. Es wird in
der Zuordnungsdatei erklärt (`prerequisites-shell`) und läuft über `topics.json` wie jedes
andere. Behandelt ist es, sobald der Lehrende es in der Verwaltung anhakt. Für den
4. Jahrgang funktioniert es später genauso.

*Alternative:* ein Modul in `curriculum.yaml`. Verworfen: Das Curriculum des 3. Jahrgangs
bleibt heuer unverändert, und Voraussetzungen haben dort kein Budget.

### F8 — Vom Quiz in den Katalog über einen Entwurf

```
Quiz-Verwaltung     Skill auf dem Rechner des Lehrenden        Fragenkatalog
 alle Fragen     -> filtern, übersetzen, Bewertung entfernen -> Entwurf prüfen,
 als Datei                                                      einfügen, committen
                    Zuordnungsdatei: Kennung und quizId      <-
```

Gefiltert wird nach der Quelle: Nur Fragen, deren Quelle mit `generated` beginnt, gibt es
ausschließlich im Quiz. Der Entwurf entsteht außerhalb des öffentlichen Repositorys; erst was der
Lehrende durchgesehen hat, kommt hinein. Die Zuordnungsdatei merkt sich, welche Quizfrage es war,
damit sie weder ein zweites Mal vorgeschlagen noch doppelt erzeugt wird.

Die exportierte Datei enthält Musterlösungen mit Bewertung. Sie liegt nur im Arbeitsordner
des Quiz, der von git ausgenommen ist.

### F9 — Öffentliche Fragen, unverändert gestellt

Der Katalog ist der Lernstoff des Quiz. Nicht Geheimhaltung, sondern die Menge der Fragen sorgt
dafür, dass man den Stoff können muss. Curriculum-Fragen werden wörtlich übernommen, das prüft ein
Skript. Katalogfragen werden übersetzt; die Übersetzung prüft der Lehrende bei der Freigabe.

*Alternative:* umformulieren und veröffentlichte Fragen sperren. War bereits gebaut und wurde am
2026-12-19 vor der Veröffentlichung vom Lehrenden verworfen.

*Nachtrag 2026-12-29:* 121 Quizfragen mit Quelle im Curriculum sind älter als diese Entscheidung
und anders formuliert. Alle lassen sich mit den Antworten im Curriculum lösen. 31 davon stellen
eine andere Aufgabe; sie stehen seit `8a3e2b7` im Fragenkatalog. Die übrigen 90 sind nur genauer
oder mit einem Beispiel gestellt und bleiben so; der Hinweis im Katalog sagt das.

### F10 — Anforderungen an das Quiz stehen im Quiz-Repository

Diese Spec regelt, was zwischen Katalog und Quiz gilt. Export und Prüfung kommen
in einen eigenen Change in `htl-quiz`, weil jenes Repository privat ist und seine eigenen
Specs führt.

## Risks / Trade-offs

- **Katalog und Quiz ändern sich nicht gleichzeitig.** Der alte Leser versteht die neue
  Gliederung nicht. → Der Katalog wird zuerst veröffentlicht, unmittelbar danach der Change im
  Quiz übernommen. Das laufende Quiz ist nicht betroffen, nur der Skill, der neue Fragen holt.
- **Offener Pull Request 4 im Fragenkatalog.** Nach der Umgliederung ließe er sich kaum mehr
  übernehmen. → Vorher entscheiden: übernehmen oder schließen.
- **Andere Lehrende suchen nach Technik.** → Die Themen heißen gleich, die Adressen bleiben,
  die Suche im Browser funktioniert.
- **Ein Quiz über wenige Themen hat nur wenige Fragen.** → Die Menge wirkt, wenn ein Quiz alle
  bisher behandelten Themen umfasst.
- **Auswendig gelernt statt verstanden.** → Bewusst in Kauf genommen; Advanced-Fragen verlangen
  eine Anwendung.
- **Im Vorrat stehen schon umformulierte Fragen.** → Unverwendete ersetzt der nächste Import,
  verwendete bearbeitet der Lehrende in der Verwaltung.
- **Die Gruppe des 5. Jahrgangs ist leer.** → Sie verweist auf den Stoffkatalog.

## Migration Plan

1. Pull Request 4 entscheiden, Zuordnung bestätigen.
2. Fragenkatalog umbauen, lokal bauen, Adressen vergleichen, veröffentlichen.
3. Zuordnungsdatei im Quiz bestätigen und den Pull Request dort übernehmen.
4. Verweise in `curriculum-syp3` veröffentlichen.
5. Fragen, die es nur im Quiz gibt, in den Katalog übernehmen.

Zurück geht es je Repository mit einem Revert; Daten im Quiz ändern sich nicht.
