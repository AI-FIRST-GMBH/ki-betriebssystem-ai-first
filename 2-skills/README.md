# 2 · Skills: Wie läuft eine Aufgabe ab?

Ein Skill ist die Anleitung für eine Aufgabe, die immer wieder gleich abläuft: Ein Mensch stößt sie an, es gibt feste
Schritte und ein festes Ergebnis. Zum Beispiel ein Angebot schreiben oder eine Support-Anfrage beantworten.

## Das Prinzip

- **Ein Skill je wiederkehrender Aufgabe.** Kein Skill ist: eine Automation, die von selbst startet, ein Prompt für etwas
  Einmaliges, oder etwas, das nur eine Person auf ihre eigene Art macht.
- **Alle Skills haben dieselbe Gliederung:** Eingabe, Ausgabe, Startprotokoll, Kontext, Schritte, Definition of Done,
  No-Gos. So führt der Agent sie verlässlich aus, und jeder im Team kann sie lesen.
- **Weniger ist mehr.** Zwei bis drei getestete Skills bringen mehr als zehn, die keiner nutzt. Fang mit Quick Wins an:
  einfach umzusetzen und lohnend.
- **Kein Skill ohne Test und ohne Besitzer.** Drei Testfragen, jede in einem neuen Chat: ein normaler Fall, ein Fall mit
  fehlender Angabe, ein kniffliger Fall. Erst dann ist er aktiv.

```mermaid
flowchart LR
    P["Profil"] --> F["Finden<br/>8 bis 12 Kandidaten"] --> A["Auswählen<br/>2 bis 3 Quick Wins"] --> B["Bauen<br/>im Interview"] --> T["Testen<br/>3 Testfragen"] --> K(["Aktiv"])
    T -. "Fehler: eine Regel ergänzen" .-> B
```

## Die Vorlage

| Datei | Wofür |
| --- | --- |
| [prompt-skills-finden.md](prompt-skills-finden.md) | leitet aus dem Profil 8 bis 12 Kandidaten ab, sortiert aus, was kein Skill ist, und bewertet den Rest |
| [prompt-skill-bauen.md](prompt-skill-bauen.md) | interviewt dich zu einer Aufgabe und gibt den fertigen Skill aus |
| [vorlage-skill.md](vorlage-skill.md) | die Gliederung zum Nachlesen, oder wenn du einen Skill von Hand schreibst |

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.5 und Schritt 2.

## Auf deiner Plattform

| | Langdock | Microsoft Copilot |
| --- | --- | --- |
| Skill anlegen | „Plugins“ › „Erstellen“ › „Skill“ › „skill-Anweisungen schreiben“ oder „skill hochladen“ | Agent Builder: Configure › Skills › Add, als `.zip` mit `SKILL.md`. Copilot Studio: nur in der Laufumgebung „Microsoft Copilot“ |
| An den Agenten hängen | am Agenten Abschnitt „Skills“ › „Skill hinzufügen“. Ein neuer Skill hängt nicht von selbst am Agenten | Agent Builder: bis 8 Skills je Agent |
| Grenzen | Name 64, Beschreibung 1.024, Anweisungen 50.000 Zeichen | 50 MB je ZIP |

Klickwege und Belege: [Langdock](../plattformen/langdock.md), [Copilot](../plattformen/copilot.md).

## Was du anders machen kannst

- **Plattform ohne Skill-Funktion:** Leg jeden Skill als eigene Datei am Agenten ab und nenne sie in den Anweisungen.
- **Skill ableiten statt bauen:** Lass die KI aus einem gelungenen Durchlauf (Chat, Ergebnis, Vorlage) den Skill
  schreiben.
- **Abschnitt „Zusatz“** nimmst du nur, wenn der Skill Prüfregeln oder Definitionen braucht.
- **Bleiben muss:** die Gliederung und der Name mit eurem Kürzel (`[kürzel]-os-…`). Der Agent nutzt nur Skills mit
  diesem Präfix.
