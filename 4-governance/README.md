# 4 · Governance: Was darf er?

Das Governance-Handbuch legt fest, was der Agent selbst tut, wo er eine Freigabe braucht und was er nie tut. Es liegt
direkt beim Agenten, nicht im Wissensordner.

## Das Prinzip

- **Die Ampel.** 🟢 Der Agent arbeitet selbstständig. 🟡 Er bereitet vor und wartet auf eine Freigabe, nach außen gehen
  nur Entwürfe. 🔴 Er bereitet nur vor, entscheiden tut ein Mensch. Hat eine Aufgabe keine Ampel, gilt 🟡.
- **Die Regeln gelten immer.** Verbote, Datenklassen und Freigabegrenzen hebt kein Skill auf, auch nicht im freien Chat.
- **Ein Text ist keine Sperre.** Was der Agent nie tun darf, zum Beispiel Mails senden oder Dateien löschen, schaltest
  du zusätzlich auf der Plattform ab.
- **Nur, was er braucht.** Der Agent bekommt nur die Integrationen und je Integration nur die Aktionen, die seine
  Aufgaben brauchen. Was nicht festgelegt ist, ist aus.
- **Im Zweifel gilt die strengere Regel.**

## Die Vorlage

| Datei | Wofür |
| --- | --- |
| [vorlage-governance-handbuch.md](vorlage-governance-handbuch.md) | Teil 1 gilt firmenweit: Grundsätze, absolute Verbote, Datenklassen, Ampel und Haltepunkte (in Skills mit ⏸️ markiert). Teil 2 gilt für eure Abteilung: was der Agent darf, was er nie darf, welche Integrationen und Aktionen er nutzt, an wen er eskaliert |
| [prompt-governance-ausfuellen.md](prompt-governance-ausfuellen.md) | füllt Teil 2 im Gespräch mit dir aus |

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitte 1.3 und 1.4.

## Auf deiner Plattform

Wie das auf deiner Plattform geht, klärt die KI mit dir und trägt es in die Übersetzungstabelle deines Projektplans ein
([SKILL.md](../SKILL.md)). Für diesen Baustein klärt sie:

- Lassen sich Aktionen, die senden, teilen oder löschen, für alle abschalten?
- Lassen sich die Aktionen einer Integration einzeln freigeben, bestätigen lassen oder abschalten?
- Gibt es eine Bestätigung je Aktion, bevor der Agent sie ausführt?
- Arbeitet jede Person mit ihrem eigenen Konto, oder handeln alle mit einem hinterlegten?

**Rückfallebene:** Lässt sich nichts abschalten, steht die Regel nur in den Anweisungen. Sag das dem Team, und gib
dem Agenten nur die Integrationen, die er wirklich braucht.

## Was du anders machen kannst

- **Teil 1** übernimmst du, wenn eure Firma keine eigenen Grundregeln hat. Gibt es ein KI-Team oder eine IT mit
  firmenweiten Regeln, stimm ihn mit ihnen ab.
- **Datenklassen, Verbote und Eskalationswege** passt du an eure Firma an.
- **Bleiben muss:** die Ampel mit ihren drei Farben und die Regel „ohne Ampel gilt 🟡“. Anweisungen und Skills verweisen
  darauf.
