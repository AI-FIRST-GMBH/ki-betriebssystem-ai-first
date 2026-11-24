# Baustein: Skills

Ein Skill ist eine Aufgabe, die immer wieder gleich abläuft: Ein Mensch stößt sie an, es gibt feste Schritte und ein festes
Ergebnis. Alle Skills haben dieselbe Gliederung, damit der Agent sie zuverlässig ausführt: Name und Beschreibung, Kopf
(Status, Stichwörter, Ampel, Besitzer, Stand), Eingabe und Ausgabe, Startprotokoll, Kontext, Schritte (SOP), Definition of
Done und No-Gos.

Weniger ist mehr: Zwei bis drei Skills, die gut funktionieren, bringen mehr als zehn, die keiner nutzt.

![So kommt ein neuer Skill ins System](../bilder/vom-kandidaten-zum-skill.png)

## Lernschleife

Wer mit einem Ergebnis nicht zufrieden ist, sagt es dem Agenten. Der Feedback-Skill bessert das Ergebnis sofort nach und
schreibt nach Freigabe genau eine Zeile ins Feedback-Log: was schiefging, welche Stelle sich ändern soll, der Text vorher
und nachher und ein fertiger Prompt für die Änderung. Der Agent ändert nie selbst einen Skill. Das macht der Besitzer des
Skills, wenn er das Log durchgeht.

## Vorlagen

| Datei | Wofür |
| --- | --- |
| [skill-vorlage.md](skill-vorlage.md) | die Gliederung für jeden neuen Skill |
| [skill-discovery.md](skill-discovery.md) | Prompt: leitet aus dem Profil 8 bis 12 Kandidaten ab und bewertet sie |
| [skill-erstellen.md](skill-erstellen.md) | Prompt: interviewt dich und füllt die Skill-Vorlage aus |
| [feedback-skill.md](feedback-skill.md) | der Skill der Lernschleife |
| [feedback-log.csv](feedback-log.csv) | die Kopfzeile des Feedback-Logs (als Tabelle anlegen) |
| [ergaenzung-notizen-skill.md](ergaenzung-notizen-skill.md) | Ergänzung für einen Skill, der Notizen zu Kunden oder Fällen anlegt |

Die zwei Skills, die die Wissensbasis pflegen, liegen bei der [Wissensbasis](../3-wissensbasis/README.md).

## So setzt du sie auf

Skills finden, bauen und testen: [Schritt 2: Erste Skills](../anleitung/schritt-2-erste-skills.md). Lernschleife und
Skills anlegen: [Schritt 1](../anleitung/schritt-1-agent-einrichten.md), Abschnitte 2.4 und 2.5. Wie das auf deiner
Plattform heißt: [tools/](../tools/README.md), Abschnitt „Skills“.
