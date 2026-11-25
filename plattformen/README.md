# Plattformen: Langdock und Microsoft Copilot

Das Konzept ist auf jeder Plattform dasselbe. Die Umsetzung nicht: Felder heißen anders, Grenzen sind andere, und
manches geht gar nicht. Die Seiten hier sind eine Hilfe mit Datum, keine Garantie: Plattformen ändern sich schneller
als diese Texte. Sieht es bei dir anders aus, gilt die Plattform. Jede Seite hier sagt weit oben, was der Admin einschalten muss. Dann folgen die Bausteine mit
Klickwegen, Integrationen und Rechten, danach „Was hier nicht geht und was du stattdessen tust“ und am Ende, was noch
offen ist.

| Plattform | Seite |
| --- | --- |
| Langdock | [langdock.md](langdock.md) |
| Microsoft Copilot (Agent Builder und Copilot Studio), noch nicht durchgespielt | [copilot.md](copilot.md) |

## Was geht wo

Die Kurzfassung für alle, die noch wählen. Einzelheiten und Doku-Links stehen auf der Seite der Plattform. „offen“
heißt: Die Doku sagt es nicht. Ob der Agent lesen und schreiben kann, klärt der Technik-Test im
[Ablauf](../ablauf-fuer-die-ki.md).

| | Langdock | Copilot Agent Builder | Copilot Studio |
| --- | --- | --- | --- |
| Geteilter Agent | ja | ja | ja, über Microsoft 365 und Teams |
| Skills eingebaut | ja, am Agenten anhängen | ja, bis 8 je Agent | nur in der Laufumgebung „Microsoft Copilot“ |
| Wissensordner aus der Ablage | ja, SharePoint, OneDrive, Google Drive, Confluence; täglicher Abgleich | ja, SharePoint bis 100 Dateien | ja, SharePoint und OneDrive |
| Agent liest Tabellen ganz | ja, Tabellen im Ordner | eingeschränkt, eine Liste; Excel besser mit einem Blatt | eingeschränkt, ohne Paginierung 256 Zeilen |
| Agent schreibt in Dateien und Tabellen | ja für Tabellen; Datei ersetzen mit Google Drive, auf SharePoint offen | **nein**, keine Aktionen | ja, über Excel- und SharePoint-Connector |
| Bestätigung vor Aktionen | ja, je Aktion, Standard an | entfällt, keine Aktionen | nur Laufumgebung „Standard“, Voreinstellung aus |
| Zeitplan oder Ereignis | ja, Workflows | eingeschränkt, geplanter Prompt | ja, mit dem Konto des Erstellers |
| Grenze der Anweisungen | 50.000 Zeichen | **8.000** (Kürzungsregel auf der Seite) | 8.000 in „Standard“ |
| ZIP im Chat hochladen | offen, die Doku nennt ZIP nur für Agenten | nicht in der Typenliste | wie Agent Builder |

**Was daraus folgt:** Kann der Agent nicht schreiben, gibt der Feedback-Skill die Zeile für das Feedback-Log aus, und
kontext-einpflegen gibt die neue Fassung der Datei aus. Du trägst beides selbst ein. Sind die Anweisungen zu lang, gilt die
Kürzungsregel auf der [Copilot-Seite](copilot.md). Die Ampel und „Wichtige Regeln“ bleiben immer.

Nutzt ihr eine andere Plattform, nimm eine der Seiten als Muster. Was die Plattform können muss, steht am Anfang im
[Ablauf](../ablauf-fuer-die-ki.md).
