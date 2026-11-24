# KI-Betriebssystem

Mit diesem Repository richtest du auf deiner KI-Plattform einen Agenten ein, der eure Abteilung oder Firma kennt: ihr
Wissen, ihre Abläufe und ihre Regeln. Eine KI führt dich dabei Schritt für Schritt durch das Setup. Du brauchst keine
Technik-Kenntnisse, nur einen Zugang zu eurer KI-Plattform (zum Beispiel Langdock, Microsoft Copilot, Claude oder ChatGPT).

## Los geht's

1. **Herunterladen und entpacken:** oben auf dieser Seite „Code“ › „Download ZIP“, dann die ZIP mit einem Doppelklick
   entpacken.
2. **Öffne einen normalen Chat** auf deiner KI-Plattform (keinen Agenten) und lade dort fünf Dateien hoch: die vier
   Dateien aus dem Ordner `anleitung` und die Seite deiner Plattform aus `tools` (zum Beispiel `tools/langdock.md`).
3. **Kopier den [Start-Prompt](START-PROMPT.md)** in denselben Chat und schick ihn ab.

Die KI fragt dich dann nach eurer Plattform, eurer Abteilung und wo eure Dateien liegen, und führt dich durch drei
Schritte: Agent einrichten, erste Skills anlegen, erstes Wissen eintragen. Sie sagt dir bei jedem Schritt, was du wo
klickst, und prüft mit dir, ob es geklappt hat.

Die Vorlagen aus `1-agent`, `2-skills`, `3-wissensbasis`, `4-governance` und `5-lernschleife` lädst du nach, sobald die
KI danach fragt; sie nennt dir den Dateinamen. Warum nicht gleich die ganze ZIP: Langdock, Copilot und Claude nennen ZIP
in ihrer Doku nicht als erlaubten Upload im Chat. Nimmt dein Chat keine `.md`-Dateien an, öffne die Datei und kopier ihren
Text in den Chat.

**Vorher wissen:** Welche Plattform nutzt ihr, und darfst du dort einen Agenten anlegen? Ob das geht und was dafür
eingeschaltet sein muss, steht auf der Seite deiner Plattform: [Langdock](tools/langdock.md),
[Microsoft Copilot](tools/copilot.md), [Claude](tools/claude.md), [ChatGPT](tools/chatgpt.md). Was auf welcher
Plattform geht, zeigt die Übersicht in [tools/](tools/README.md).

## Was du am Ende hast

Einen Agenten, den euer Team gemeinsam nutzt und der mit jedem Feedback besser wird. Er ist aus diesen Bausteinen gebaut:

| Baustein | Was er ist | Vorlagen |
| --- | --- | --- |
| **Agent** | nimmt Aufgaben an, sucht den passenden Skill und führt ihn aus; kennt das Profil der Abteilung | [1-agent/](1-agent/README.md) |
| **Skills** | Anleitungen für wiederkehrende Aufgaben, zum Beispiel Angebote schreiben oder Anfragen beantworten | [2-skills/](2-skills/README.md) |
| **Wissensbasis** | euer Wissen als Textdateien und Tabellen in einem Ordner, mit einem Wegweiser (Kontext-Index) | [3-wissensbasis/](3-wissensbasis/README.md) |
| **Governance** | was der Agent selbst darf, wo er eine Freigabe braucht und was er nie tut | [4-governance/](4-governance/README.md) |
| **Lernschleife** | mit jedem Feedback wird der Agent besser: Korrekturen landen im Feedback-Log, veraltetes Wissen wird nach Freigabe eingepflegt, ein Mensch übernimmt an einem festen Termin | [5-lernschleife/](5-lernschleife/README.md) |
| **Integrationen** | die Verbindungen zu euren Systemen (Ablage, Tabellen, Mail, CRM), je Plattform anders eingerichtet | [tools/](tools/README.md) |

Automatisierungen, also Aufgaben, die von selbst starten, kommen erst später, wenn Skills von Hand zuverlässig laufen
([mehr dazu](docs/automatisierungen.md)).

![Die Bausteine: Agent, Skills, Kontext, Tools, Regeln, Automatisierungen, Lernschleife](docs/bilder/bausteine.png)

## Was hier liegt

| Ordner | Wofür | Wer liest es |
| --- | --- | --- |
| [START-PROMPT.md](START-PROMPT.md) | der Prompt, mit dem die KI dich durch das Setup führt | du, dann die KI |
| [anleitung/](anleitung/) | die drei Schritte des Setups und der Technik-Test | die KI im Setup (und du, wenn du nachlesen willst) |
| [1-agent/](1-agent/README.md), [2-skills/](2-skills/README.md), [3-wissensbasis/](3-wissensbasis/README.md), [4-governance/](4-governance/README.md), [5-lernschleife/](5-lernschleife/README.md) | die Vorlagen, die die KI mit dir ausfüllt | die KI im Setup, danach dein Agent |
| [tools/](tools/README.md) | je Plattform: einrichten, Integrationen verbinden, abschalten, Grenzen | die KI im Setup und du |
| [docs/](docs/README.md) | für Menschen: Weg in die Abteilung mit Rollen und Workshop, Grafiken, ein Beispiel-Wissensordner, Nachrüsten | du, wenn du es brauchst |

Die Vorlagen stammen aus dem DepartmentOS-Kurs von AI FIRST. Stellen mit ✏️ füllst du selbst aus (oder die KI mit dir),
Lücken stehen als [OFFEN].

Lizenz: siehe [LICENSE.md](LICENSE.md).
