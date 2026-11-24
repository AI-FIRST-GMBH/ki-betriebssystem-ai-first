# Tools: das System auf deiner Plattform einrichten

Die Vorlagen funktionieren auf jeder KI-Plattform, auf der du einen Agenten mit Anweisungen, Wissensdateien und Skills
anlegen kannst. Jede Seite hier beginnt mit „Einrichten Schritt für Schritt“: was der Admin einschalten muss, wie du den
Agenten anlegst, welche Integrationen du wie verbindest (Dateien, Tabellen, Mail, CRM) und mit welchen Rechten. Danach
folgen die Bausteine einzeln und „Was hier nicht geht und was du stattdessen tust“.

| Plattform | Seite |
| --- | --- |
| Langdock | [langdock.md](langdock.md) |
| Microsoft Copilot (Agent Builder und Copilot Studio) | [copilot.md](copilot.md) |
| Claude | [claude.md](claude.md) |
| ChatGPT | [chatgpt.md](chatgpt.md) |

## Was geht wo

Stand 24.11.2026. Kurzfassung; jede Angabe steht mit Doku-Link auf der Seite der Plattform. „offen“ heißt: Die Doku sagt
es nicht, prüf es im [Technik-Test](../anleitung/technik-test-und-testfaelle.md).

| | Langdock | Copilot Agent Builder | Copilot Studio | Claude | ChatGPT |
| --- | --- | --- | --- | --- | --- |
| Geteilter Agent | ja | ja | ja, über Microsoft 365 und Teams | ja, öffentliches Projekt | ja, Workspace Agent (oder geteiltes Projekt) |
| Skills eingebaut | ja, am Agenten anhängen | ja, bis 8 je Agent | nur in der Laufumgebung „Microsoft Copilot“ | ja, Owner stellt für alle bereit | ja, am Agenten anhängen |
| Wissensordner aus der Ablage | ja, SharePoint, OneDrive, Google Drive, Confluence; täglicher Abgleich | ja, SharePoint bis 100 Dateien | ja, SharePoint und OneDrive | eingeschränkt, Projektwissen; Drive nicht in geteilten Projekten | eingeschränkt, Live-Suche über Drive oder SharePoint |
| Agent liest Tabellen ganz | ja, Tabellen im Ordner | eingeschränkt, eine Liste, Excel besser mit einem Blatt | eingeschränkt, ohne Paginierung 256 Zeilen | offen | offen |
| Agent schreibt in Dateien und Tabellen | ja für Tabellen; Datei ersetzen offen | **nein**, keine Aktionen | ja, über Excel- und SharePoint-Connector | eingeschränkt | eingeschränkt, ganze Dateien ja, einzelne Zeilen offen |
| Bestätigung vor Aktionen | ja, je Aktion, Standard an | entfällt (keine Aktionen) | nur Laufumgebung „Standard“, Voreinstellung aus | ja, „Needs approval“ je Werkzeug | ja, Standard „Always ask“ |
| Zeitplan oder Ereignis | ja, Workflows | eingeschränkt, geplanter Prompt | ja, mit dem Konto des Erstellers | eingeschränkt, Zeitplan in Cowork | ja, Agent-Zeitplan |
| Grenze der Anweisung | 50.000 Zeichen | **8.000** (Kürzungsregel auf der Seite) | 8.000 in „Standard“ | Projekt offen | offen |
| ZIP im Chat hochladen | offen, Doku nennt ZIP nur für Agenten | nicht in der Typenliste | wie Agent Builder | nicht in der Typenliste | nur mit Data Analysis |

**Was daraus folgt:** Kann der Agent auf deiner Plattform nicht schreiben, gibt der Feedback-Skill die Zeile für das
Feedback-Log aus, und kontext-einpflegen gibt die neue Fassung der Datei aus. Du trägst beides selbst ein. Ist die
Anweisung zu lang, streich zuerst den Abschnitt „Dateien und konkurrierende Skills“ (893 Zeichen); Ampel und „Wichtige
Regeln“ nie.

Steht deine Plattform nicht hier, nimm eine Seite als Muster. Kennt die KI im Setup einen Klickweg nicht, schlägt sie in der
offiziellen Doku nach und bittet dich erst danach um einen Screenshot.
