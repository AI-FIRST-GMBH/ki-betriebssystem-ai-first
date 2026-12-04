# 4 · Konnektoren: Wo arbeitet er?

Konnektoren verbinden den Agenten mit euren Systemen: Ablage, Mail, Kalender, CRM und Tabellen. Über sie liest er, was
eine Aufgabe braucht, und legt dort sein Ergebnis ab, zum Beispiel einen Antwort-Entwurf im Postfach. Je nach Plattform
heißen sie auch Integrationen, Connectors oder Aktionen.

## Das Prinzip

- **Nur anbinden, was eine Aufgabe braucht.** Jeder Konnektor gehört zu einem Skill oder einer festen Aufgabe. Ein
  System, das keine Aufgabe braucht, bleibt draußen. Was nicht in der Liste steht, ist aus.
- **Erst lesen, dann schreiben.** Am Anfang liest der Agent nur. Schreiben darf er dort, wo ein Skill es braucht, und
  dann nur das Nötige: einen Entwurf anlegen statt senden. Soll er erst nach einem Ja schreiben, steht „nur mit
  Bestätigung“ dabei.
- **Mit den Rechten der Person, nie mit mehr.** Der Agent sieht nur, was die Person sehen darf, die mit ihm arbeitet.
- **Rechte vergibt das Quellsystem.** Wer was sehen darf, regelt ihr in der Ablage, im Postfach oder im CRM, nicht in
  den Anweisungen. Fehlt dem Agenten ein Zugriff, sagt er es. Er umgeht ihn nie.
- **Was er nie tun darf, ist abgeschaltet.** Werkzeuge zum Senden, Teilen oder Löschen, die das Governance-Handbuch verbietet,
  schaltest du auf der Plattform ab. Ein Verbot im Text ist keine Sperre (siehe [Governance](../5-governance/README.md)).
- **Jede Anbindung mit einem Lesetest.** Ein Konnektor gilt erst als angebunden, wenn der Agent dort etwas liest, das
  nur dort steht, zum Beispiel den Titel der neuesten Datei in einem Ordner. Darf er dort schreiben, kommt ein
  Schreibtest dazu: Er legt etwas Harmloses an, und ihr seht im System selbst nach, ob es dort steht. Ein
  bestandener Lesetest heißt nicht, dass Schreiben klappt.

```mermaid
flowchart LR
    A["Aufgabe<br/>braucht ein System"] --> R["Recht festlegen<br/>lesen, schreiben nur wo nötig"] --> V["Verbinden<br/>mit dem Konto der Person"] --> T["Lesetest<br/>etwas, das nur dort steht"] --> L(["in der Liste"])
    R -. "Senden, Teilen, Löschen" .-> X["auf der Plattform abschalten"]
```

## Die Vorlage

| Datei | Wofür |
| --- | --- |
| [prompt-konnektoren-planen.md](prompt-konnektoren-planen.md) | leitet aus dem Profil und euren Skills ab, welche Systeme der Agent braucht, mit welchem Recht und was abgeschaltet wird. Gibt die Liste mit einem Lesetest je System aus |
| [vorlage-konnektoren.md](vorlage-konnektoren.md) | die Liste der Konnektoren: System, wofür, Recht des Agenten, was abgeschaltet ist, Lesetest, Schreibtest |

Am Ende steht eine Liste der angebundenen Systeme mit Zweck, Lese- oder Schreibrecht und bestandenem Lesetest,
wo der Agent schreibt, auch mit bestandenem Schreibtest. Das
Feedback-Log und den Wissensordner bindest du schon in der Lernschleife und der Wissensbasis an. Sie stehen trotzdem in
der Liste, damit sie vollständig ist.

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.7.

## Auf deiner Plattform

Wie das auf deiner Plattform geht, klärt die KI mit dir und trägt es in die Übersetzungstabelle deines Projektplans ein
([SKILL.md](../SKILL.md)). Für diesen Baustein klärt sie:

- Welche Konnektoren gibt es dort, und welche muss der Admin erst freischalten?
- Gilt ein Konnektor für alle Agenten oder je Agent?
- Arbeitet er mit dem Konto der Person, die fragt, oder mit einem hinterlegten Konto für alle?
- Lassen sich einzelne Werkzeuge eines Konnektors abschalten, zum Beispiel Senden, während Entwurf anlegen bleibt?
- Fehlt ein Konnektor: Gibt es einen allgemeinen Weg, etwa über eine Schnittstelle (API oder MCP-Server)?

**Rückfallebene:** Gibt es für ein System keinen Konnektor, gibt die Person dem Agenten den Inhalt als Datei oder Text,
und der Agent gibt sein Ergebnis zum Kopieren aus.

## Was du anders machen kannst

- **Klein anfangen:** Ablage und Tabellen reichen für den Start. Mail, Kalender und CRM kommen dazu, wenn ein Skill sie
  braucht.
- **Ort der Liste:** Die Liste kann beim Projektplan, im kontext-index (Tab Orte) oder in einer eigenen Tabelle stehen.
  Wichtig ist, dass jemand sie aktuell hält.
- **Ein Konto für alle:** Arbeiten alle über ein hinterlegtes Konto, sieht der Agent für jeden dasselbe. Gib ihm dann
  nur Lesezugriff auf das, was alle sehen dürfen, und sag es dem Team.
- **Bleiben muss:** Der Agent arbeitet mit den Rechten der Person, nie mit mehr. Jede Anbindung ist mit einem Lesetest
  geprüft.
