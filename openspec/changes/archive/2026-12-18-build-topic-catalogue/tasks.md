# Tasks

> Prüfbefehle laufen aus dem Wurzelverzeichnis. „Tests“ heißt
> `python3 -m pytest tools/tests -q`, „Prüfung“ heißt `python3 tools/check-curriculum.py`.

## 1. Stoffkatalog als Daten

- [x] 1.1 Lader `tools/catalogue.py` für `catalogue.yaml` (Aufbau K2, Regelfall der Stufen, Jahrgang aus `taught_in`, Stand nach K5); Prüfung: Tests zeigen, dass ein verschobenes Thema ohne Änderung am Katalog im neuen Jahrgang erscheint und dass der Stand mit `status: ready` wechselt
- [x] 1.2 Prüfung `catalogue` in `tools/check-curriculum.py` (IDs, bekannte Themen und Begriffe, Pflichtangaben, unbekannte Felder, Zweck ohne Maturanummer, keine Klassen-Organisation); Prüfung: je Regel ein roter Testfall, dazu ein grüner
- [x] 1.3 Prüfung `coverage` (alle Nummern, nur ganze Zahlen im gültigen Bereich, alle weiterführenden Themen); Prüfung: rote Testfälle für fehlende Nummer, Text statt Zahl und Thema ohne Eintrag
- [x] 1.4 `catalogue.yaml` mit den 33 Einträgen aus K12; Prüfung: `--only catalogue,coverage` ohne Befund
- [x] 1.5 `README.adoc` und `tools/README.adoc`: neue Datei, Zuständigkeit, Regeln für Einträge; Prüfung: die genannten Befehle laufen wie beschrieben

## 2. Begriffsbestimmungen als Daten

- [x] 2.1 Lader für `glossary.yaml` (Aufbau K6); Prüfung: Tests für freigegebene und offene Begriffe
- [x] 2.2 Prüfung `glossary`: Angaben bei `ready`, Herkunft, doppelte Benennung, Verbindung mit dem Katalog; Prüfung: je Regel ein roter Testfall, dazu ein grüner
- [x] 2.3 Abgleich mit den Terminologie-Abschnitten der Module nach K7; Prüfung: Tests für abweichende Übersetzung, Synonym, Klammerzusatz, Sammelzelle und beide Spaltenreihenfolgen
- [x] 2.4 `glossary.yaml` mit den 16 Begriffen der ersten Lieferung als Entwurf (`planned`), abgestimmt mit den Aussagen der Module; Prüfung: `--only glossary` ohne Befund
- [x] 2.5 Dokumentation des Glossars und der Freigabe in `README.adoc`; Prüfung: der beschriebene Weg führt bei einem Testbegriff von `planned` zu `ready`
- [x] 2.6 Freigabe der 16 Definitionen durch den Lehrenden; Prüfung: alle 16 stehen auf `ready`, die Prüfung ist ohne Befund

## 3. Seiten und Testverzeichnis

- [x] 3.1 `tools/gen-catalogue.py` erzeugt `catalogue.adoc` nach K9 (Übersicht, nach Maturanummer, Lücken, optionale Themen); Prüfung: Tests für Sprungmarken, Stufen, Lücken und optionale Einträge
- [x] 3.2 Derselbe Generator erzeugt `glossary.adoc`; Prüfung: Test zeigt, dass der Entwurfstext eines offenen Begriffs nicht ausgegeben wird
- [x] 3.3 Testverzeichnis mit `--entries` und `--lang`; Prüfung: Tests für vollständige Adressen, beide Sprachen und den Abbruch bei unbekannter ID
- [x] 3.4 Einbindung in `local-convert.sh` und Verweise auf `site/index.adoc`; Prüfung: lokaler Build endet mit Exit-Code 0, beide Seiten liegen unter `build/site/`
- [x] 3.5 Aufruf des Testverzeichnisses in `tools/README.adoc`; Prüfung: der dokumentierte Befehl erzeugt die Ausgabe für die Einträge der 5AHITM

## 4. Externe Adressen

- [x] 4.1 `tools/link-report.py` prüft die externen Adressen aus Katalog und Glossar, blockiert nie und ist in `tools/README.adoc` beschrieben; Prüfung: Test mit nachgestelltem Abruf, dazu ein Lauf gegen die echten Adressen

## 5. Gesamtprüfung

- [x] 5.1 Prüfung, Tests und lokaler Build laufen gemeinsam ohne Fehler; alle internen Verweise und Sprungmarken der zwei neuen Seiten treffen ein Ziel
- [x] 5.2 Nach der Freigabe zum Pushen: Pipeline grün, beide Seiten und eine Sprungmarke sind auf GitHub Pages erreichbar

## Workflow follow-up

- Module `compose-*` und `minikube-*` im Zuschnitt K11 schreiben, im Change
  `define-syp3-curriculum`.
- Change archivieren, wenn die Definitionen freigegeben sind.
