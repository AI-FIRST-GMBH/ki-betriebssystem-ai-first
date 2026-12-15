# 6 · Lernschleife: Wie wird er besser?

Mit jedem Feedback wird der Agent besser. Die Lernschleife sorgt dafür, dass eine Korrektur nicht im Chat verschwindet,
sondern dauerhaft im System landet. Sie hat zwei Teile: Feedback macht die Skills besser, und die Kontext-Ernte bringt
neues Wissen aus Meetings und Kanälen in die Wissensbasis.

## Das Prinzip

- **Feedback geht direkt an den Agenten.** Wer mit einem Ergebnis unzufrieden ist, sagt es im Chat. Der Agent bessert
  sofort nach.
- **Dauerhaft wird es erst durch einen Menschen.** Der Agent hält fest, was sich ändern soll. Einen Skill ändert er nie
  selbst, und er behauptet nie, dass etwas „künftig gilt“, bevor ein Mensch es übernommen hat.
- **Ein fester Termin.** Jemand geht die Einträge durch und übernimmt sie. Ohne Termin bleibt alles liegen.
- **Wissen wird geerntet, nicht nur gemeldet.** Vieles, was dauerhaft gelten soll, sagt niemand dem Agenten: Es steht
  in einer Meeting-Notiz oder im Team-Kanal. Das Team markiert es mit „Fürs Wiki“, der Agent sammelt es regelmäßig aus
  festen Quellen ein und schlägt je Fund vor, was sich in der Wissensbasis ändern soll. Eingepflegt wird erst nach dem
  Ja des Besitzers.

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
| [skill-kontext-ernte.md](skill-kontext-ernte.md) | liest in festen Quellen nur die Stellen mit „Fürs Wiki“, die seit der letzten Ernte neu sind, und legt je Fund einen Vorschlag mit Quelle, Datei, Vorher und Nachher vor. Schreibt selbst nie in die Wissensbasis. Du trägst fünf Werte ein: Kürzel, Quellen mit Link, Markierung, Besitzer, Datum |

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.4. Die Kontext-Ernte richtest du am Ende von Abschnitt 1.7
ein, wenn Wissensbasis und Konnektoren stehen. Liefert ein Skill trotz Feedback nicht, hilft die Liste „Wenn
ein Skill nicht liefert“ in Schritt 2 des Ablaufs.

## Auf deiner Plattform

Wie das auf deiner Plattform geht, klärt die KI mit dir und trägt es in die Übersetzungstabelle deines Projektplans ein
([SKILL.md](../SKILL.md)). Für diesen Baustein klärt sie:

- Wo kann das Feedback-Log liegen, und kann der Agent eine Zeile anfügen?
- Braucht die Tabelle dafür ein bestimmtes Format?
- Wer braucht Bearbeitungsrecht am Log? Arbeitet jede Person mit ihrem eigenen Konto, jede, die Feedback gibt.
- Welche Quellen kann der Agent für die Kontext-Ernte lesen, und erkennt er dort die Markierung „Fürs Wiki“?

**Rückfallebene:** Der Feedback-Skill gibt die fertige Zeile aus, und der Besitzer fügt sie ein. Kann der Agent eine
Quelle nicht lesen, kopiert jemand die markierten Stellen in den Chat, und der Agent erntet von dort.

## Was du anders machen kannst

- **Kleinste Fassung:** eine geteilte Liste „Was soll der Agent anders machen?“ und ein fester Termin. Der
  Feedback-Skill nimmt dir nur das Aufschreiben ab.
- **Ort und Rhythmus:** Das Log kann auch in Notion liegen. Unser Vorschlag für den Termin: in den ersten Wochen
  wöchentlich 30 Minuten, danach monatlich.
- **Zweiter Kanal:** Für alles, was nicht in den Chat passt, reichen fünf Minuten im Team-Meeting.
- **Ernte klein anfangen:** eine oder zwei Quellen, einmal pro Woche im Termin der Lernschleife. Läuft das zuverlässig,
  kann die Ernte von selbst starten.
- **Bleiben muss:** Ein Mensch gibt jede dauerhafte Änderung frei. Skills ändert nur ein Mensch, nie der Agent.
