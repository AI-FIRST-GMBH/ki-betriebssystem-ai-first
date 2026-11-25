# Plattformen

Das Konzept ist auf jeder Plattform dasselbe. Die Umsetzung nicht: Felder heißen anders, Grenzen sind andere, und
manches geht gar nicht. Die Seiten hier sind eine Hilfe mit Datum, keine Garantie: Plattformen ändern sich schneller
als diese Texte. Sieht es bei dir anders aus, gilt die Plattform.

| Plattform | Seite |
| --- | --- |
| Langdock | [langdock.md](langdock.md) |

Eine Seite für Microsoft Copilot folgt später. Nutzt ihr eine andere Plattform, nimm die Langdock-Seite als Muster: Sie
sagt zuerst, was der Admin einschalten muss, dann je Baustein, wo du klickst, danach „Was hier nicht geht und was du
stattdessen tust“ und am Ende, was noch offen ist. Was eine Plattform können muss, steht am Anfang im
[Ablauf](../ablauf-fuer-die-ki.md).

## Was in Langdock geht

| | Langdock |
| --- | --- |
| Geteilter Agent | ja |
| Skills eingebaut | ja, am Agenten anhängen |
| Wissensordner aus der Ablage | ja, SharePoint, OneDrive, Google Drive, Confluence; täglicher Abgleich |
| Agent liest Tabellen ganz | ja, Tabellen im Ordner |
| Agent schreibt in Dateien und Tabellen | ja für Tabellen; Datei ersetzen mit Google Drive, auf SharePoint offen |
| Bestätigung vor Aktionen | ja, je Aktion, Standard an |
| Zeitplan oder Ereignis | ja, Workflows |
| Grenze der Anweisungen | 50.000 Zeichen |

„offen“ heißt: Die Doku sagt es nicht. Ob der Agent lesen und schreiben kann, klärt der Technik-Test im
[Ablauf](../ablauf-fuer-die-ki.md). Kann er nicht schreiben, gibt der Feedback-Skill die Zeile für das Feedback-Log aus,
und kontext-einpflegen gibt die neue Fassung der Datei aus. Du trägst beides selbst ein.
