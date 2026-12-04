# 1 · Agent: Wer macht die Arbeit?

Ein gemeinsamer Agent für das ganze Team. Er nimmt Aufgaben an, sucht den passenden Skill und führt ihn aus. So arbeiten
alle mit demselben Wissen und denselben Abläufen, statt jeder für sich zu chatten.

## Das Prinzip

- **Ein Agent für alle, nicht ein Chat je Person.** Nur so sammelt sich an einer Stelle, was das Team lernt.
- **Er führt Skills aus, statt zu improvisieren.** Wiederkehrende Aufgaben laufen über eine feste Anleitung. Alles andere
  beantwortet er direkt.
- **Er kennt euer Profil:** Auftrag, Leistungen, Rollen, Ablauf, Systeme, typische Anfragen, Tonfall und Begriffe. Er
  liest es bei jeder Aufgabe.
- **Er fragt nach, statt zu raten.** Eine Aktion meldet er erst als erledigt, wenn sie wirklich geklappt hat.

## Die Vorlage

| Datei | Wofür |
| --- | --- |
| [vorlage-anweisungen.md](vorlage-anweisungen.md) | die Anweisungen des Agenten: Rolle, Wissensbasis, Routing (Skill oder direkte Antwort), Skill-Auswahl, Ausführung mit Ampel, Feedback, Regeln. Du setzt nur fünf Angaben ein: Name, Abteilung, Firma, Kürzel der Skills, Name des Wissensordners |
| [prompt-anweisungen-ausfuellen.md](prompt-anweisungen-ausfuellen.md) | setzt die fünf Angaben für dich ein |
| [vorlage-profil.md](vorlage-profil.md) | das Profil auf einer Seite, in acht Abschnitten |
| [prompt-profil-interview.md](prompt-profil-interview.md) | fragt dich Abschnitt für Abschnitt und füllt das Profil aus. Mach das mit jemandem, der die Abläufe gut kennt |

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitte 1.1 und 1.2.

## Auf deiner Plattform

Wie das auf deiner Plattform geht, klärt die KI mit dir und trägt es in die Übersetzungstabelle deines Projektplans ein
([SKILL.md](../SKILL.md)). Für diesen Baustein klärt sie:

- Wo entsteht ein Agent, den das ganze Team nutzt, und wie teilst du ihn?
- Wie lang dürfen seine Anweisungen sein? Passt die Vorlage nicht, gilt die Kürzungsregel unten.
- Wie hängst du Dateien direkt an den Agenten, etwa Profil und Governance-Handbuch?
- Mit wessen Konto arbeitet der Agent, wenn jemand anderes mit ihm schreibt?
- Welches Modell nutzt er, und wo stellst du es um?

**Rückfallebene:** Kann die Plattform keine Dateien direkt am Agenten halten, kommen Profil und Handbuch in den
Wissensordner, und die Anweisungen nennen sie beim Namen.

## Was du anders machen kannst

- **Name und Kürzel** wählst du frei.
- **Kürzen**, wenn das Feld deiner Plattform kleiner ist. Zuerst den Abschnitt „Dateien und konkurrierende Skills“.
  Die Ampel und „Wichtige Regeln“ bleiben immer.
- **Ohne Feedback-Skill starten:** Streich die Stellen, die auf ihn verweisen. **Ohne Index starten:** Der Agent sagt
  dann offen, dass der Index fehlt, und arbeitet nach den Dateien, die der Skill nennt.
- **Bleiben muss:** Routing, Skill-Auswahl, Ausführung, die Ampel und „Wichtige Regeln“ in den Anweisungen. Im Profil
  bleiben Kopf, Überschriften und Reihenfolge. Darauf verweisen die Skills.
