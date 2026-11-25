# 5 · Lernschleife: Wie wird er besser?

Mit jedem Feedback wird der Agent besser. Die Lernschleife sorgt dafür, dass eine Korrektur nicht im Chat verschwindet,
sondern dauerhaft im System landet.

## Das Prinzip

- **Feedback geht direkt an den Agenten.** Wer mit einem Ergebnis unzufrieden ist, sagt es im Chat. Der Agent bessert
  sofort nach.
- **Dauerhaft wird es erst durch einen Menschen.** Der Agent hält fest, was sich ändern soll. Einen Skill ändert er nie
  selbst, und er behauptet nie, dass etwas „künftig gilt“, bevor ein Mensch es übernommen hat.
- **Ein fester Termin.** Jemand geht die Einträge durch und übernimmt sie. Ohne Termin bleibt alles liegen.

```mermaid
flowchart LR
    N["Nutzen<br/>echte Aufgaben"] --> F["Feedback geben<br/>der Agent bessert nach"] --> L["Festhalten<br/>eine Zeile im Feedback-Log"] --> R["Review<br/>ein Mensch übernimmt"] --> N
```

Am Ende ändert sich entweder ein Skill, weil der Ablauf nicht passte, oder eine Wissensdatei, weil ein Fakt falsch war
oder fehlte. Einen Skill ändert immer ein Mensch. Eine Wissensdatei schreibt der Agent selbst, aber erst nach Freigabe
des Besitzers, mit dem Skill „kontext-einpflegen“ aus der [Wissensbasis](../3-wissensbasis/README.md).

## Die Vorlage

| Datei | Wofür |
| --- | --- |
| [skill-feedback.md](skill-feedback.md) | nimmt Feedback auf, bessert das Ergebnis nach und schreibt nach deiner Freigabe genau eine Zeile ins Log: was schiefging, welche Stelle sich ändern soll, der Text vorher und nachher und ein fertiger Prompt für die Änderung. Du trägst vier Werte ein: Kürzel, Link zum Log, Besitzer, Datum |
| [vorlage-feedback-log.csv](vorlage-feedback-log.csv) | die Kopfzeile des Feedback-Logs mit 18 Spalten. Leg sie als Tabelle an |

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.4. Liefert ein Skill trotz Feedback nicht, hilft die Liste „Wenn
ein Skill nicht liefert“ in Schritt 2 des Ablaufs.

## Auf deiner Plattform

| | Langdock | Microsoft Copilot |
| --- | --- | --- |
| Wo das Log liegt | als Tabelle in Excel auf SharePoint oder in Google Sheets | als Excel-Tabelle auf SharePoint oder als SharePoint-Liste |
| Schreibt der Agent selbst? | ja, über die Tabellen-Integration am Agenten, mit Bestätigung | Agent Builder: nein. Der Skill gibt die fertige Zeile aus, und der Besitzer fügt sie ein. Copilot Studio: ja, über den Excel-Connector |

Klickwege und Belege: [Langdock](../plattformen/langdock.md), [Copilot](../plattformen/copilot.md).

## Was du anders machen kannst

- **Kleinste Fassung:** eine geteilte Liste „Was soll der Agent anders machen?“ und ein fester Termin. Der
  Feedback-Skill nimmt dir nur das Aufschreiben ab.
- **Ort und Rhythmus:** Das Log kann auch in Notion liegen. Unser Vorschlag für den Termin: in den ersten Wochen
  wöchentlich 30 Minuten, danach monatlich.
- **Zweiter Kanal:** Für alles, was nicht in den Chat passt, reichen fünf Minuten im Team-Meeting.
- **Bleiben muss:** Ein Mensch gibt jede dauerhafte Änderung frei. Skills ändert nur ein Mensch, nie der Agent.
