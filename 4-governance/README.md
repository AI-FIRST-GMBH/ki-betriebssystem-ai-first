# 4 · Governance: Was darf er?

Das Governance-Handbuch legt fest, was der Agent selbst tut, wo er eine Freigabe braucht und was er nie tut. Es liegt
direkt beim Agenten, nicht im Wissensordner.

## Das Prinzip

- **Die Ampel.** 🟢 Der Agent arbeitet selbstständig. 🟡 Er bereitet vor und wartet auf eine Freigabe, nach außen gehen
  nur Entwürfe. 🔴 Er bereitet nur vor, entscheiden tut ein Mensch. Hat eine Aufgabe keine Ampel, gilt 🟡.
- **Die Regeln gelten immer.** Verbote, Datenklassen und Freigabegrenzen hebt kein Skill auf, auch nicht im freien Chat.
- **Ein Text ist keine Sperre.** Was der Agent nie tun darf, zum Beispiel Mails senden oder Dateien löschen, schaltest
  du zusätzlich auf der Plattform ab.
- **Im Zweifel gilt die strengere Regel.**

## Die Vorlage

| Datei | Wofür |
| --- | --- |
| [vorlage-governance-handbuch.md](vorlage-governance-handbuch.md) | Teil 1 gilt firmenweit: Grundsätze, absolute Verbote, Datenklassen, Ampel und Haltepunkte (in Skills mit ⏸️ markiert). Teil 2 gilt für eure Abteilung: was der Agent darf, was er nie darf, an wen er eskaliert |
| [prompt-governance-ausfuellen.md](prompt-governance-ausfuellen.md) | füllt Teil 2 im Gespräch mit dir aus |

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.3.

## Auf deiner Plattform

| | Langdock | Microsoft Copilot |
| --- | --- | --- |
| Rot als Sperre | Der Admin schaltet Aktionen ab, die senden, teilen oder veröffentlichen: Workspace settings › Integrations › Integration › „Action view“. Löschen: „Enable delete actions“ aus | Agent Builder: Der Agent hat keine Aktionen, es gibt nichts zu sperren. Copilot Studio: Welche Connectoren erlaubt sind, legt die IT in der Data Policy fest |
| Gelb als Freigabe | Bestätigung je Aktion am Agenten, standardmäßig an | Copilot Studio (Standard): „Ask the end user before running“ je Werkzeug. Die Voreinstellung ist aus, also einschalten |
| Mit wessen Konto | Jede Person arbeitet mit ihrem eigenen Konto. Für schreibende Aktionen keine vorausgewählte Verbindung setzen | Copilot Studio: „End user“ lassen, nicht „Maker-provided“ |

Klickwege und Belege: [Langdock](../plattformen/langdock.md), [Copilot](../plattformen/copilot.md).

## Was du anders machen kannst

- **Teil 1** übernimmst du, wenn eure Firma keine eigenen Grundregeln hat. Gibt es ein KI-Team oder eine IT mit
  firmenweiten Regeln, stimm ihn mit ihnen ab.
- **Datenklassen, Verbote und Eskalationswege** passt du an eure Firma an.
- **Bleiben muss:** die Ampel mit ihren drei Farben und die Regel „ohne Ampel gilt 🟡“. Anweisungen und Skills verweisen
  darauf.
