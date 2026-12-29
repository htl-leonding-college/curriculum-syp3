# Zuordnung der 86 Fragen

Vom Lehrenden bestätigt am 2026-12-19. Grundlage sind die 83 Fragen aus `fragenkatalog@687990a`
und drei weitere aus Pull Request 4.

- **Gruppe:** dort, wo man die Antwort zum ersten Mal braucht. Geprüft wurde, ob ein Modul
  des 3. Jahrgangs den Inhalt behandelt.
- **Stufe:** F = Foundation, A = Advanced, wie bisher.
- **Matura:** Nummern, abgeleitet aus `catalogue.yaml` über das Thema. Gehört ein Thema zu
  mehreren Einträgen, zählen nur die gemeinsamen Nummern. Die Ableitung ist grob: Sie gilt
  für das Thema, nicht für die einzelne Frage.

| Gruppe | Fragen |
|---|---|
| Voraussetzungen | 2, dazu etwa 15 neue |
| 3. Jahrgang | 70 |
| 4. Jahrgang | 9 |
| 5. Jahrgang | 0 |
| Außerhalb von SYP | 5 |

## Entschieden

1. **`git config`, Cherry Picking, DNS, Ports, `netstat`:** 3. Jahrgang, obwohl kein Modul sie
   eigens behandelt. Ein belegter Port wird zum Beispiel erst mit Containern zum Problem.
2. **nginx-Status und Cronjobs:** 4. Jahrgang.
3. **Java, Quarkus, GitHub Classroom:** eigener Abschnitt am Ende, außerhalb der Gruppen.
4. **UML:** Die fünf Überschriften ohne Frage werden durch Verweise auf die Fragen der Module
   `uml-*` ersetzt. Ihre Adressen bleiben.
5. **Pull Request 4:** wird vor dem Umbau übernommen.

## Voraussetzungen (2)

### Shell (2)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 1 | Umgebungsvariable für Aufruf mitgeben | F | – | – | ja |  |
| 2 | Umgebungsvariable setzen | F | – | – | ja |  |

## 3. Jahrgang (70)

### Git (22)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 3 | git Architektur und Kommandos | F | `git-basics` | 28 | ja |  |
| 4 | Erstellung eines Repositories | F | `git-basics` | 28 | ja |  |
| 5 | Den vorletzten Commit aus-checken | F | `git-basics` | 28 | ja |  |
| 6 | git in Teams | F | `git-conflicts-remotes` | 28 | ja |  |
| 7 | `.gitignore` | F | `git-basics` | 28 | ja |  |
| 8 | ssh in github | F | `ssh-keys-and-sessions` | – | ja | Modul gibt es inzwischen, bisher git-basics |
| 9 | `git pull` vs `git fetch` | A | `git-conflicts-remotes` | 28 | ja |  |
| 10 | Cherry Picking | F | `git-pull-requests` | 28 | ja | Im Curriculum nur in einer Übung |
| 11 | gh-pages aktivieren | F | `gh-actions-pages` | 29 | ja |  |
| 12 | git Konfiguration 1 | F | `git-basics` | 28 | ja | In keinem Modul erklärt; erledigt das Setup-Skript |
| 13 | git Konfiguration 2 | F | `git-basics` | 28 | ja | In keinem Modul erklärt; erledigt das Setup-Skript |
| 14 | git Konfiguration 3 | F | `git-basics` | 28 | ja | In keinem Modul erklärt; erledigt das Setup-Skript |
| 15 | git Konfiguration 4 | F | `git-basics` | 28 | ja | In keinem Modul erklärt; erledigt das Setup-Skript |
| 16 | git Konfiguration 5 | F | `git-basics` | 28 | ja | In keinem Modul erklärt; erledigt das Setup-Skript |
| 17 | git Konfiguration 6 | F | `git-basics` | 28 | ja | In keinem Modul erklärt; erledigt das Setup-Skript |
| 18 | git Konfiguration 7 | F | `git-basics` | 28 | ja | In keinem Modul erklärt. Lösung falsch, siehe unten |
| 19 | Unterschied merge vs rebase | F | `git-branching` | 28 | ja |  |
| 20 | github Template Repo | F | `git-pull-requests` | 28 | ja | Inzwischen im Modul, bisher übergangen |
| 21 | github commit logs | F | `git-basics` | 28 | ja |  |
| 22 | git fork | F | `git-pull-requests` | 28 | ja | Aus Pull Request 4 |
| 23 | Pull request | F | `git-pull-requests` | 28 | ja | Aus Pull Request 4 |
| 24 | gh-pages | F | `gh-actions-pages` | 29 | ja | Aus Pull Request 4 |

### Docker und Docker Compose (22)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 25 | Auflisten aller Container | F | `docker-basics` | – | ja |  |
| 26 | Auflisten aller Images | F | `docker-basics` | – | ja |  |
| 27 | Container starten | F | `docker-basics` | – | ja |  |
| 28 | Container stoppen | F | `docker-basics` | – | ja |  |
| 29 | Container löschen | F | `docker-basics` | – | ja |  |
| 30 | Volumes löschen | F | `docker-volumes-config` | – | ja |  |
| 31 | Alle Docker-Elemente löschen | F | `docker-basics` | – | ja |  |
| 32 | Image bauen | F | `docker-images` | – | ja |  |
| 33 | COPY im Dockerfile | F | `docker-images` | – | **fehlt** |  |
| 34 | Image nach ghcr.io pushen | F | `docker-images` | – | ja |  |
| 35 | docker exec | F | `docker-basics` | – | ja |  |
| 36 | Starten von Docker Compose im Vordergrund | F | `compose-basics` | – | ja |  |
| 37 | Starten von Docker Compose im Hintergrund | F | `compose-basics` | – | ja |  |
| 38 | Stoppen von Docker Compose | F | `compose-basics` | – | ja |  |
| 39 | Beenden von Docker Compose | F | `compose-basics` | – | ja |  |
| 40 | Anzeigen der Logs von Docker Compose | F | `compose-basics` | – | ja |  |
| 41 | postgres-Backup eines Containers | F | `compose-multi-service` | – | ja | `pg_dump` steht dort, bisher docker-volumes-config |
| 42 | postgres-Backup in Container wiederherstellen | F | `compose-multi-service` | – | ja | `pg_dump` steht dort, bisher docker-volumes-config |
| 43 | `.dockerignore` | F | `docker-images` | – | ja |  |
| 44 | Umgebungsvariable in Docker-Compose setzen | F | `compose-multi-service` | – | **fehlt** | Bisher compose-basics |
| 45 | Health Check in Docker Compose | F | `compose-networks-dependencies` | – | ja |  |
| 46 | docker compose stop vs. down | F | `compose-basics` | – | ja |  |

### Kubernetes (2)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 47 | Imperativ vs. deklarativ | A | `minikube-basics` | – | ja | Begriff des 3. Jahrgangs |
| 48 | Was versteht man unter einem "Kubernetes Manifest"? | A | `minikube-deploy` | 15, 29 | **fehlt** |  |

### Netzwerk und Server (5)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 49 | Was ist ein Domain Name Service (DNS)? | F | – | – | **fehlt** | In keinem Modul |
| 50 | Kopieren auf einen entfernten Server | F | `ssh-keys-and-sessions` | – | ja | Modul gibt es inzwischen, bisher übergangen |
| 51 | Port Forwarding | F | `ssh-keys-and-sessions` | – | ja | Modul gibt es inzwischen, bisher übergangen |
| 52 | Prozess mit Port | F | – | – | ja | In keinem Modul |
| 53 | Troubleshooting: `netstat` nicht gefunden | F | – | – | ja | In keinem Modul |

### Asciidoctor (14)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 54 | Was ist Asciidoctor? | F | `asciidoctor-basics` | – | ja |  |
| 55 | Präambel / Preamble | F | `asciidoctor-basics` | – | ja |  |
| 56 | Admonitions | F | `asciidoctor-basics` | – | ja |  |
| 57 | Callouts | F | `asciidoctor-basics` | – | ja |  |
| 58 | Callouts und Kommentarzeichen | F | `asciidoctor-basics` | – | ja |  |
| 59 | adoc in github-Environment | F | `asciidoctor-basics` | – | ja |  |
| 60 | Nummerierung vermeiden | F | `asciidoctor-basics` | – | ja |  |
| 61 | Nummerierung der Überschriften | F | `asciidoctor-basics` | – | ja |  |
| 62 | Links in neuen Tabs öffnen | F | `asciidoctor-basics` | – | ja |  |
| 63 | Keyboard-Macro | F | `asciidoctor-basics` | – | ja |  |
| 64 | Seitenumbrüche in pdf-Dokumenten | F | `asciidoctor-basics` | – | ja |  |
| 65 | Tabellen | F | `asciidoctor-basics` | – | ja |  |
| 66 | Aufzählung in Kleinbuchstaben | F | `asciidoctor-basics` | – | **fehlt** |  |
| 67 | Wie erstellt man zusammenklappbaren Text? | F | `asciidoctor-basics` | – | ja |  |

### UML (5)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 68 | Class Diagrams | – | `uml-class-object` | 11 | **fehlt** | Nur Überschrift, keine Frage |
| 69 | Object Diagrams | – | `uml-class-object` | 11 | **fehlt** | Nur Überschrift, keine Frage |
| 70 | Deploymant Diagrams | – | `uml-architecture` | 15 | **fehlt** | Nur Überschrift, keine Frage |
| 71 | Activity Diagrams | – | `uml-activity-state` | 13, 17 | **fehlt** | Nur Überschrift, keine Frage |
| 72 | State Diagrams | – | `uml-activity-state` | 13, 17 | **fehlt** | Nur Überschrift, keine Frage |

## 4. Jahrgang (9)

### Kubernetes (4)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 73 | Was bedeutet der Begriff "ephemeral"? | A | – | – | ja | Kommt in keinem Modul des 3. Jahrgangs vor |
| 74 | Was versteht man unter einem "sidecar container"? | A | – | – | ja | Kommt in keinem Modul des 3. Jahrgangs vor |
| 75 | Was ist ein "init container"? | A | – | – | **fehlt** | Kommt in keinem Modul des 3. Jahrgangs vor |
| 76 | Wie funktioniert ein "liveness probe" und ein "readiness probe"? | A | – | – | ja | Kommt in keinem Modul des 3. Jahrgangs vor |

### Netzwerk und Server (5)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 77 | Was ist ein Reverse Proxy? | F | – | – | ja | Passt zu Ingress |
| 78 | Den Status für nginx anzeigen lassen | F | – | – | ja | Betrieb eines Servers, nicht im Stoffkatalog |
| 79 | Wie kann man Tasks unter Linux zeitgesteuert automatisieren? | F | – | – | ja | Betrieb eines Servers, nicht im Stoffkatalog |
| 80 | Wie kann man sich die derzeitigen Cronjobs anzeigen lassen? | F | – | – | ja | Betrieb eines Servers, nicht im Stoffkatalog |
| 81 | Wie kann man sich die derzeitigen Cronjobs editieren? | F | – | – | ja | Betrieb eines Servers, nicht im Stoffkatalog |

## Außerhalb von SYP (5)

### Java (1)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 82 | manifest.xml | F | – | – | **fehlt** |  |

### Quarkus (Jakarta EE) (2)

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 83 | Was ist Quarkus? | A | – | – | **fehlt** |  |
| 84 | JPA - Lifecycle einer entity | A | – | – | ja |  |

### GitHub Classroom (2)

_Am 2026-12-19 auf Wunsch des Lehrenden samt Adressen entfernt: GitHub hat das Produkt eingestellt._

| Nr | Frage | Stufe | Thema im Curriculum | Matura | Lösung | Hinweis |
|---|---|---|---|---|---|---|
| 85 | Wie kann man ein GitHub Classroom Assignment erstellen? | F | – | – | ja |  |
| 86 | Wie kann man in ein GitHub Classroom Assignment, das bereits von Schülern angenommen wurde, Änderungen einpflegen? | F | – | – | ja |  |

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

Ohne Lösung waren 15 Fragen. Davon sind 5 leere UML-Überschriften, 2 liegen außerhalb von SYP,
und 2 hat Pull Request 4 beantwortet. Es bleiben 6.
