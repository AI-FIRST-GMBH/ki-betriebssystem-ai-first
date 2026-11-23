# Ausbau-Weg: das Betriebssystem in einem Repository
Stand: 17.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link.

Ein Repository ist ein versionierter Ordner, z. B. auf GitHub. Jede Änderung wird festgehalten, jede Fassung lässt sich
wiederherstellen, und Änderungen laufen als Änderungsvorschlag (Pull Request), den ein Mensch freigibt. Für diesen Weg
brauchst du einen Agenten, der direkt mit Dateien arbeitet, z. B. einen Coding-Agenten wie Claude Code oder Codex. Er ist
mehr Aufwand als der Start-Weg im KI-Tool, aber er erlaubt etwas, das der Start-Weg nicht kann: Regeln mechanisch prüfen.

## Wo kommt was hin?
| Was | Wohin im Repository | Hinweis |
| --- | --- | --- |
| Kern-Anweisung | `AGENTS.md` im Hauptordner | Offene Konvention für Anweisungen an Coding-Agenten ([agents.md](https://agents.md)). Agenten, die eine eigene Datei erwarten (z. B. `CLAUDE.md` bei Claude Code, [Doku](https://docs.claude.com/en/docs/claude-code/memory)), bekommen dort nur einen Verweis auf `AGENTS.md`. |
| Persönliche Anweisung | auf dem eigenen Rechner, z. B. im Benutzerordner des Agenten | nie ins Repository, weil alle mit Zugriff es sehen |
| Wissensbasis (Themen-Dateien) | `kontext/<bereich>/<thema>.md` | eine Datei je Thema, Kopf mit `beschreibung` und `geprueft` |
| Index | `kontext/index.md` und `kontext/<bereich>/index.md` | ein kleines Programm kann ihn aus den Beschreibungen erzeugen und prüfen |
| Landkarte | `kontext/landkarte.md` | Änderungen gibt die Geschäftsführung frei |
| Skills | `skills/<name>/SKILL.md` | offener Standard für Skills ([agentskills.io](https://agentskills.io)); manche Agenten erwarten einen eigenen Ordner, dann dorthin verweisen |
| Prüffälle | `pruef-faelle/<skill>.md` oder `skills/<name>/evals/` | beim Test nicht im Startkontext des Agenten |
| Prüfer | Skill `skills/pruefer/`, als Subagent je Runde neu | Subagent = zweiter Agent, der nur sieht, was er mitbekommt |
| Ampel und Regeln | `AGENTS.md` und `regeln/` | dazu die Rechte-Einstellungen des Agenten (welche Befehle und Werkzeuge erlaubt sind) |
| Automatisierungen | `automatisierungen/<name>.md` | ausgelöst über geplante Aufgaben des Agenten oder einen Zeitplan in der CI, z. B. GitHub Actions ([Doku](https://docs.github.com/actions)) |
| Logbuch | wie im Start-Weg in einem Tool, nicht im Repository | Einträge enthalten Ergebnisse aus Tools mit Rechten |
| OS-Check | Skill und Prüfprogramm | läuft wöchentlich |

## Was du zusätzlich bekommst
- **Freigabe durch den Besitzer:** Mit einer Datei `CODEOWNERS` legt GitHub fest, wer Änderungen an welchem Ordner freigeben
  muss ([Doku](https://docs.github.com/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)).
  Der Hauptzweig wird geschützt, sodass nichts ohne Freigabe hineinkommt.
- **Prüfprogramme:** Kleine Programme prüfen bei jedem Änderungsvorschlag, ob jede Themen-Datei Beschreibung und Prüfdatum
  hat, ob Links ins Leere zeigen, ob ein Skill seine Pflichtabschnitte hat oder ob sensible Daten hineingeraten sind. Ein
  Beispiel ist das Prüftor in [../.github/pruefung/README.md](../.github/pruefung/README.md).
- **Sperren als Code:** Viele Coding-Agenten erlauben Regeln, die bestimmte Werkzeuge oder Befehle vor der Ausführung
  blockieren. So wird „nie senden“ von einer Anweisung zu einer Sperre. Wie das geht, steht in der Doku deines Agenten.
  [OFFEN: Doku-Links je Coding-Agent]
- **Verlauf:** Die alte Fassung jeder Datei steht in der Historie. Deshalb gilt in der Wissensbasis „ersetzen statt anhängen“.

## Was du abschalten musst
Dasselbe wie im Start-Weg: Alle Aktionen der Connectors, die senden, löschen oder teilen, sind aus
([../4-vorlagen/regeln/sperren-checkliste.md](../4-vorlagen/regeln/sperren-checkliste.md)). Zusätzlich: Der Agent darf nicht direkt
in den Hauptzweig schreiben, nur Änderungsvorschläge anlegen. Gib ihm keine Rechte, das Repository öffentlich zu stellen
oder zu löschen.

## So erkennt der Einrichtungs-Skill diesen Weg
Der Agent sieht einen Ordner mit Dateien und kann sie lesen und schreiben, oft auch Befehle ausführen. Er nennt der Person,
in welchem Ordner er arbeitet und ob es ein Git-Repository ist. Seine verfügbaren Werkzeuge kann er aus seiner eigenen
Werkzeugliste nennen. [OFFEN: Klickpfade je Coding-Agent stehen in dessen Doku]
