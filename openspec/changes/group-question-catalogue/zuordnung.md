# Zuordnung der 83 Fragen

Vorschlag vom 2026-12-19 auf Basis von `fragenkatalog@687990a`. Er wird vor der Umsetzung vom
Lehrenden bestätigt.

- **Gruppe:** dort, wo man die Antwort zum ersten Mal braucht. Geprüft wurde, ob ein Modul
  des 3. Jahrgangs den Inhalt behandelt.
- **Stufe:** F = Foundation, A = Advanced, wie bisher.
- **Matura:** Nummern, abgeleitet aus `catalogue.yaml` über das Thema. Gehört ein Thema zu
  mehreren Einträgen, zählen nur die gemeinsamen Nummern. Die Ableitung ist grob: Sie gilt
  für das Thema, nicht für die einzelne Frage.
- **?** im Hinweis: unsicher, bitte ansehen.

| Gruppe | Fragen |
|---|---|
| Voraussetzungen | 2, dazu etwa 15 neue |
| 3. Jahrgang | 67 |
| 4. Jahrgang | 9 |
| 5. Jahrgang | 0 |
| Außerhalb von SYP | 5 |

## Bitte entscheiden

1. **git Konfiguration (Nr. 12 bis 18):** kein Modul erklärt `git config`, das Setup-Skript
   erledigt es. Vorschlag: 3. Jahrgang.
2. **Cherry Picking (Nr. 10):** kommt nur in einer Übung vor. Vorschlag: 3. Jahrgang.
3. **DNS, Prozess mit Port, `netstat` (3. Jahrgang, Netzwerk und Server):** in keinem Modul.
   Vorschlag: 3. Jahrgang, weil ein belegter Port erst mit Containern zum Problem wird.
4. **nginx-Status und Cronjobs (4. Jahrgang):** Betrieb eines Servers, kommt im Stoffkatalog
   nicht vor. Vorschlag: 4. Jahrgang.
5. **Java, Quarkus, GitHub Classroom:** gehören zu SEW beziehungsweise richten sich an
   Lehrende. Vorschlag: eigener Abschnitt am Ende, außerhalb der Gruppen.
6. **UML:** fünf Überschriften ohne Frage. Vorschlag: durch einen Verweis auf die Fragen der
   Module `uml-*` ersetzen.

## Voraussetzungen (2)

### Shell (2)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 1 | Umgebungsvariable für Aufruf mitgeben | F | – | – | ja |  |
| 2 | Umgebungsvariable setzen | F | – | – | ja |  |

## 3. Jahrgang (67)

### Git (19)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 3 | git Architektur und Kommandos | F | `git-basics` | 28 | ja |  |
| 4 | Erstellung eines Repositories | F | `git-basics` | 28 | ja |  |
| 5 | Den vorletzten Commit aus-checken | F | `git-basics` | 28 | ja |  |
| 6 | git in Teams | F | `git-conflicts-remotes` | 28 | ja |  |
| 7 | `.gitignore` | F | `git-basics` | 28 | ja |  |
| 8 | ssh in github | F | `ssh-keys-and-sessions` | – | ja | Modul gibt es inzwischen, bisher git-basics |
| 9 | `git pull` vs `git fetch` | A | `git-conflicts-remotes` | 28 | ja |  |
| 10 | Cherry Picking | F | `git-pull-requests` | 28 | ja | ? Im Curriculum nur in einer Übung; sonst 4 |
| 11 | gh-pages aktivieren | F | `gh-actions-pages` | 29 | ja |  |
| 12 | git Konfiguration 1 | F | `git-basics` | 28 | ja | ? In keinem Modul erklärt; erledigt das Setup-Skript |
| 13 | git Konfiguration 2 | F | `git-basics` | 28 | ja | ? In keinem Modul erklärt; erledigt das Setup-Skript |
| 14 | git Konfiguration 3 | F | `git-basics` | 28 | ja | ? In keinem Modul erklärt; erledigt das Setup-Skript |
| 15 | git Konfiguration 4 | F | `git-basics` | 28 | ja | ? In keinem Modul erklärt; erledigt das Setup-Skript |
| 16 | git Konfiguration 5 | F | `git-basics` | 28 | ja | ? In keinem Modul erklärt; erledigt das Setup-Skript |
| 17 | git Konfiguration 6 | F | `git-basics` | 28 | ja | ? In keinem Modul erklärt; erledigt das Setup-Skript |
| 18 | git Konfiguration 7 | F | `git-basics` | 28 | ja | ? In keinem Modul erklärt. Lösung falsch, siehe unten |
| 19 | Unterschied merge vs rebase | F | `git-branching` | 28 | ja |  |
| 20 | github Template Repo | F | `git-pull-requests` | 28 | **fehlt** | Inzwischen im Modul, bisher übergangen |
| 21 | github commit logs | F | `git-basics` | 28 | **fehlt** |  |

### Docker und Docker Compose (22)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 22 | Auflisten aller Container | F | `docker-basics` | – | ja |  |
| 23 | Auflisten aller Images | F | `docker-basics` | – | ja |  |
| 24 | Container starten | F | `docker-basics` | – | ja |  |
| 25 | Container stoppen | F | `docker-basics` | – | ja |  |
| 26 | Container löschen | F | `docker-basics` | – | ja |  |
| 27 | Volumes löschen | F | `docker-volumes-config` | – | ja |  |
| 28 | Alle Docker-Elemente löschen | F | `docker-basics` | – | ja |  |
| 29 | Image bauen | F | `docker-images` | – | ja |  |
| 30 | COPY im Dockerfile | F | `docker-images` | – | **fehlt** |  |
| 31 | Image nach ghcr.io pushen | F | `docker-images` | – | ja |  |
| 32 | docker exec | F | `docker-basics` | – | ja |  |
| 33 | Starten von Docker Compose im Vordergrund | F | `compose-basics` | – | ja |  |
| 34 | Starten von Docker Compose im Hintergrund | F | `compose-basics` | – | ja |  |
| 35 | Stoppen von Docker Compose | F | `compose-basics` | – | ja |  |
| 36 | Beenden von Docker Compose | F | `compose-basics` | – | ja |  |
| 37 | Anzeigen der Logs von Docker Compose | F | `compose-basics` | – | ja |  |
| 38 | postgres-Backup eines Containers | F | `compose-multi-service` | – | ja | `pg_dump` steht dort, bisher docker-volumes-config |
| 39 | postgres-Backup in Container wiederherstellen | F | `compose-multi-service` | – | ja | `pg_dump` steht dort, bisher docker-volumes-config |
| 40 | `.dockerignore` | F | `docker-images` | – | ja |  |
| 41 | Umgebungsvariable in Docker-Compose setzen | F | `compose-multi-service` | – | **fehlt** | Bisher compose-basics |
| 42 | Health Check in Docker Compose | F | `compose-networks-dependencies` | – | ja |  |
| 43 | docker compose stop vs. down | F | `compose-basics` | – | ja |  |

### Kubernetes (2)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 44 | Imperativ vs. deklarativ | A | `minikube-basics` | – | ja | Begriff des 3. Jahrgangs |
| 45 | Was versteht man unter einem "Kubernetes Manifest"? | A | `minikube-deploy` | 15, 29 | **fehlt** |  |

### Netzwerk und Server (5)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 46 | Was ist ein Domain Name Service (DNS)? | F | – | – | **fehlt** | ? In keinem Modul; sonst Voraussetzung |
| 47 | Kopieren auf einen entfernten Server | F | `ssh-keys-and-sessions` | – | ja | Modul gibt es inzwischen, bisher übergangen |
| 48 | Port Forwarding | F | `ssh-keys-and-sessions` | – | ja | Modul gibt es inzwischen, bisher übergangen |
| 49 | Prozess mit Port | F | – | – | ja | ? In keinem Modul; sonst Voraussetzung |
| 50 | Troubleshooting: `netstat` nicht gefunden | F | – | – | ja | ? In keinem Modul; sonst Voraussetzung |

### Asciidoctor (14)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 51 | Was ist Asciidoctor? | F | `asciidoctor-basics` | – | ja |  |
| 52 | Präambel / Preamble | F | `asciidoctor-basics` | – | ja |  |
| 53 | Admonitions | F | `asciidoctor-basics` | – | ja |  |
| 54 | Callouts | F | `asciidoctor-basics` | – | ja |  |
| 55 | Callouts und Kommentarzeichen | F | `asciidoctor-basics` | – | ja |  |
| 56 | adoc in github-Environment | F | `asciidoctor-basics` | – | ja |  |
| 57 | Nummerierung vermeiden | F | `asciidoctor-basics` | – | ja |  |
| 58 | Nummerierung der Überschriften | F | `asciidoctor-basics` | – | ja |  |
| 59 | Links in neuen Tabs öffnen | F | `asciidoctor-basics` | – | ja |  |
| 60 | Keyboard-Macro | F | `asciidoctor-basics` | – | ja |  |
| 61 | Seitenumbrüche in pdf-Dokumenten | F | `asciidoctor-basics` | – | ja |  |
| 62 | Tabellen | F | `asciidoctor-basics` | – | ja |  |
| 63 | Aufzählung in Kleinbuchstaben | F | `asciidoctor-basics` | – | **fehlt** |  |
| 64 | Wie erstellt man zusammenklappbaren Text? | F | `asciidoctor-basics` | – | ja |  |

### UML (5)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 65 | Class Diagrams | – | `uml-class-object` | 11 | **fehlt** | Nur Überschrift, keine Frage |
| 66 | Object Diagrams | – | `uml-class-object` | 11 | **fehlt** | Nur Überschrift, keine Frage |
| 67 | Deploymant Diagrams | – | `uml-architecture` | 15 | **fehlt** | Nur Überschrift, keine Frage |
| 68 | Activity Diagrams | – | `uml-activity-state` | 13, 17 | **fehlt** | Nur Überschrift, keine Frage |
| 69 | State Diagrams | – | `uml-activity-state` | 13, 17 | **fehlt** | Nur Überschrift, keine Frage |

## 4. Jahrgang (9)

### Kubernetes (4)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 70 | Was bedeutet der Begriff "ephemeral"? | A | – | – | ja | Kommt in keinem Modul des 3. Jahrgangs vor |
| 71 | Was versteht man unter einem "sidecar container"? | A | – | – | ja | Kommt in keinem Modul des 3. Jahrgangs vor |
| 72 | Was ist ein "init container"? | A | – | – | **fehlt** | Kommt in keinem Modul des 3. Jahrgangs vor |
| 73 | Wie funktioniert ein "liveness probe" und ein "readiness probe"? | A | – | – | ja | Kommt in keinem Modul des 3. Jahrgangs vor |

### Netzwerk und Server (5)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 74 | Was ist ein Reverse Proxy? | F | – | – | ja | Passt zu Ingress |
| 75 | Den Status für nginx anzeigen lassen | F | – | – | ja | ? Betrieb eines Servers, nicht im Stoffkatalog |
| 76 | Wie kann man Tasks unter Linux zeitgesteuert automatisieren? | F | – | – | ja | ? Betrieb eines Servers, nicht im Stoffkatalog |
| 77 | Wie kann man sich die derzeitigen Cronjobs anzeigen lassen? | F | – | – | ja | ? Betrieb eines Servers, nicht im Stoffkatalog |
| 78 | Wie kann man sich die derzeitigen Cronjobs editieren? | F | – | – | ja | ? Betrieb eines Servers, nicht im Stoffkatalog |

## Außerhalb von SYP (5)

### Java (1)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 79 | manifest.xml | F | – | – | **fehlt** |  |

### Quarkus (Jakarta EE) (2)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 80 | Was ist Quarkus? | A | – | – | **fehlt** |  |
| 81 | JPA - Lifecycle einer entity | A | – | – | ja |  |

### GitHub Classroom (2)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 82 | Wie kann man ein GitHub Classroom Assignment erstellen? | F | – | – | ja |  |
| 83 | Wie kann man in ein GitHub Classroom Assignment, das bereits von Schülern angenommen wurde, Änderungen einpflegen? | F | – | – | ja |  |
## Neue Fragen für die Voraussetzungen

Vorschlag für 15 Fragen, alle Foundation, jeweils mit Lösung für Linux und macOS:

1. In welchem Verzeichnis bin ich, und was liegt darin? (`pwd`, `ls -la`)
2. Verzeichnis wechseln, auch eine Ebene höher und ins Home-Verzeichnis (`cd`)
3. Absoluter und relativer Pfad: Was ist der Unterschied?
4. Verzeichnisse anlegen, auch verschachtelt (`mkdir -p`)
5. Dateien kopieren, verschieben, umbenennen (`cp`, `mv`)
6. Dateien und Verzeichnisse löschen; warum ist `rm -rf` gefährlich?
7. Den Inhalt einer Datei ansehen (`cat`, `less`, `tail -f`)
8. Text in Dateien suchen (`grep`)
9. Ausgabe in eine Datei umleiten (`>`, `>>`)
10. Ausgabe an einen anderen Befehl weitergeben (`|`)
11. Ein Skript ausführbar machen und starten (`chmod +x`, `./`)
12. Hilfe zu einem Befehl finden (`man`, `--help`)
13. Einen laufenden Befehl abbrechen (Ctrl+C)
14. Was bewirkt `sudo`, und wann verwendet man es nicht?
15. Ein Befehl wird nicht gefunden: Was prüft man? (`which`, `PATH`)

## Fehler, die beim Durchsehen aufgefallen sind

| Frage | Befund |
|---|---|
| git Konfiguration 7 | Die Frage verlangt, Credentials aus der Keychain zu löschen. Die Lösung entfernt nur Name und E-Mail aus der Konfiguration. |
| Auflisten aller Container, aller Images | `docker ps` und `docker images` gelten dort als „deprecated“. Laut `docker ps --help` sind es gleichwertige Aliasse. |
| Cherry Picking | Im Beispiel steht `git switch log` statt `git log`. |
| Umgebungsvariable setzen | `echo %MY_ENV_VAR%` gilt für die Eingabeaufforderung, nicht für die PowerShell. |
| Unterschied merge vs rebase, Was ist Asciidoctor?, „ephemeral“ | Die Lösung besteht nur aus Links. |
| Health Check in Docker Compose | Das verlangte Beispiel mit PostgreSQL fehlt in der Lösung. |

Ohne Lösung sind 15 Fragen. Davon sind 5 leere UML-Überschriften, 2 liegen außerhalb von SYP,
und für 2 liegt eine Antwort im offenen Pull Request 4 des Fragenkatalogs.
