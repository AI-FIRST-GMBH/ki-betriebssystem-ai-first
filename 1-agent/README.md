# Baustein: Agent

Der Agent nimmt Aufgaben an, sucht den passenden Skill und führt ihn aus. Das ganze Team arbeitet mit demselben Agenten,
demselben Wissen und denselben Abläufen. Seine Anweisungen sagen ihm, wer er ist, welches Wissen er nutzt, wann er welchen
Skill lädt, wo er eine Freigabe braucht und wie er mit Feedback umgeht.

Zum Agenten gehört das **Profil**: eine Seite, die beschreibt, wer die Abteilung oder Firma ist (Auftrag und Ziele,
Leistungen, Team und Rollen, Ablauf, Systeme, typische Anfragen, Tonfall, Begriffe). Der Agent liest es bei jeder
Skill-Ausführung, und aus ihm findest du später die Skills. Das Profil liegt direkt beim Agenten, nicht im Wissensordner.

## Vorlagen

| Datei | Wofür |
| --- | --- |
| [anweisungen-des-agenten.md](anweisungen-des-agenten.md) | die Anweisungen (System-Prompt) des Agenten: Rolle, Wissensbasis, Routing, Skill-Auswahl, Ausführung, Feedback, Regeln. Du setzt nur fünf Angaben ein: Name, Abteilung, Firma, Kürzel der Skills, Name des Wissensordners |
| [abteilungsprofil.md](abteilungsprofil.md) | das Profil der Abteilung oder Firma |
| [anpass-prompts.md](anpass-prompts.md) | Prompts, die dir Frage für Frage stellen und Anweisungen, Profil und Governance-Handbuch für dich ausfüllen |

## So setzt du ihn auf

[Schritt 1: Agent einrichten](../anleitung/schritt-1-agent-einrichten.md), Abschnitte 2.1 und 2.2. Wie das auf deiner
Plattform heißt: [tools/](../tools/README.md), Abschnitt „Agent“.
