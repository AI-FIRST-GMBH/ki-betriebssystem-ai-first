# Baustein: Wissensbasis

Die Wissensbasis ist alles, was der Agent wissen soll. Sie liegt in einem Wissensordner (zum Beispiel SharePoint, OneDrive
oder Google Drive): Textdateien und Tabellen, dazu eine Tabelle, die dem Agenten den Weg zeigt. Das nennen wir
Kontext-Layer. Vier Bausteine reichen:

- **Wissensdateien:** eine Textdatei (.md) je Thema, oben ein Kopf mit Beschreibung, Besitzer und Datum, an jeder Aussage
  ihre Quelle. Lücken stehen als [OFFEN: ...], Abweichungen als [WIDERSPRUCH: ...].
- **kontext-index:** eine Tabelle, die der Agent immer zuerst liest. Sie sagt, welcher Skill und welche Datei zu einer
  Aufgabe gehören. Der Index ist bewusst eine Tabelle: Verbundene Textdateien liest der Agent meist nur abschnittsweise,
  Tabellen liest er ganz.
- **kontext-log:** eine Tabelle mit einer Zeile je Änderung am Wissen.
- **Zwei Skills:** kontext-einpflegen trägt neues Wissen nach Freigabe ein, kontext-pflege prüft, was veraltet ist.

Zehn aktuelle Dokumente bringen mehr als zweihundert alte. In die Wissensbasis kommt nur, was eure Skills wirklich
brauchen, meist 5 bis 12 Dateien.

![Der Agent findet Wissen über Index und Skill](../bilder/wissen-ueber-index-und-skill.png)

## Vorlagen

| Datei | Wofür |
| --- | --- |
| [vorlagen/](vorlagen/) | leerer kontext-index, kontext-log und die Vorlage für eine Kontextdatei, zum Kopieren in deinen Wissensordner |
| [wissensbasis-vorlagen.md](wissensbasis-vorlagen.md) | Kopfzeilen aller Tabellen und Aufbau einer Kontextdatei, falls du sie selbst anlegst |
| [kontext-einpflegen.md](kontext-einpflegen.md), [kontext-pflege.md](kontext-pflege.md) | die beiden Kontext-Skills |
| [start-prompt-wissensbasis.md](start-prompt-wissensbasis.md) | Prompt: richtet die Wissensbasis gemeinsam mit dem Agenten ein |
| [update-prompt.md](update-prompt.md) | Prompt: rüstet bestehende Anweisungen auf den Kontext-Layer nach |
| [prompts/](prompts/) | W1 bis W5: Themen festlegen, Bestand prüfen, Dokument aufbereiten, aus Mails und Tickets zusammenziehen, im Interview aufschreiben |
| [muster/](muster/) | ein ausgefüllter Wissensordner am Beispiel Vertrieb. Firmen, Gespräche und Inhalte sind erfunden, Preise sind Platzhalter |

## So setzt du sie auf

[Schritt 1](../anleitung/schritt-1-agent-einrichten.md), Abschnitt 2.6, dann
[Schritt 3: Wissen eintragen](../anleitung/schritt-3-wissen-eintragen.md). Hast du schon einen Agenten:
[Wissensbasis nachrüsten](../anleitung/update-wissensbasis-nachruesten.md). Wie das auf deiner Plattform heißt:
[tools/](../tools/README.md), Abschnitt „Wissensbasis“.
