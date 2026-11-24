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

| | Langdock | Microsoft Copilot |
| --- | --- | --- |
| Wo der Agent entsteht | Agents › „Create agent“ | im Agent Builder (einfach, ohne Aktionen) oder in Copilot Studio (mit Aktionen) |
| Anweisungen | Feld „Instructions“, bis 50.000 Zeichen. Die Vorlage passt ohne Kürzen | höchstens 8.000 Zeichen. Die Vorlage hat leer 8.000 und liegt genau an der Grenze |
| Profil | als Datei in der Zeile „Files“ am Agenten | als Wissen am Agenten. Der Agent Builder nimmt kein `.md`, speichere es als `.docx` oder `.txt` |
| Teilen | mit dem Workspace, Gruppen oder einzelnen Personen | Agent Builder: „Share“. Copilot Studio: über Microsoft 365 und Teams |

Klickwege und Belege: [Langdock](../plattformen/langdock.md), [Copilot](../plattformen/copilot.md).

## Was du anders machen kannst

- **Name und Kürzel** wählst du frei.
- **Kürzen**, wenn das Feld deiner Plattform kleiner ist. Die Reihenfolge steht bei
  [Copilot](../plattformen/copilot.md), Abschnitt „Kürzen auf 8.000 Zeichen“.
- **Ohne Feedback-Skill starten:** Streich die Stellen, die auf ihn verweisen. **Ohne Index starten:** Der Agent sagt
  dann offen, dass der Index fehlt, und arbeitet nach den Dateien, die der Skill nennt.
- **Bleiben muss:** Routing, Skill-Auswahl, Ausführung, die Ampel und „Wichtige Regeln“ in den Anweisungen. Im Profil
  bleiben Kopf, Überschriften und Reihenfolge. Darauf verweisen die Skills.
