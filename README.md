# KI-Betriebssystem

Oft wird KI heute als Werkzeug genutzt: Einzelne Menschen chatten mit einer KI. Die größere Wirkung entsteht, wenn die KI
das Wissen, die Abläufe, die Werkzeuge und die Regeln einer Organisation kennt und aus Feedback lernt. Ein
KI-Betriebssystem legt Wissen, Abläufe und Werkzeuge an einen gemeinsamen Ort. Der Mensch gibt das Ziel vor, ein Agent
erledigt die Arbeit nach festen Anleitungen, und jedes Feedback macht ihn besser.

Dieses Repository beschreibt die Bausteine eines KI-Betriebssystems, liefert für jeden Baustein erprobte Vorlagen und
zeigt je KI-Plattform, wie du ihn dort am besten anbindest. Es funktioniert für eine Abteilung genauso wie für eine ganze
Firma.

![Die Bausteine: Agent, Skills, Kontext, Tools, Regeln, Automatisierungen, Lernschleife](bilder/bausteine.png)

## Die Bausteine

| Baustein | Was er ist | Vorlagen |
| --- | --- | --- |
| **Agent** | nimmt Aufgaben an, sucht den passenden Skill und führt ihn aus; kennt das Profil der Abteilung oder Firma | [1-agent/](1-agent/README.md) |
| **Skills** | Anleitungen für wiederkehrende Aufgaben, zum Beispiel Angebote schreiben oder Anfragen beantworten; dazu die Lernschleife: Der Agent hält fest, was nicht gepasst hat, ein Mensch prüft und gibt frei | [2-skills/](2-skills/README.md) |
| **Wissensbasis** | das Wissen, das eine Aufgabe braucht, als Textdateien und Tabellen mit einem Wegweiser (Kontext-Index) | [3-wissensbasis/](3-wissensbasis/README.md) |
| **Governance** | was der Agent selbst darf, wo er eine Freigabe braucht und was er nie tut: Grundsätze, Verbote, Datenklassen, Ampel | [4-governance/](4-governance/README.md) |
| **Automatisierungen** | Aufgaben, die zu einer festen Zeit oder bei einem Ereignis von selbst starten, erst wenn sie von Hand zuverlässig laufen | [5-automatisierungen/](5-automatisierungen/README.md) |

Die **Tools**, also die Systeme, mit denen auch Menschen arbeiten (Mail, Kalender, CRM, Ablage), bindest du über
Integrationen an. Wie das auf deiner Plattform geht, steht in [tools/](tools/README.md).

Dahinter stehen fünf Prinzipien: Die KI kennt das Wissen, das auch Menschen haben, weil alles Wichtige aufgeschrieben ist.
Sie kennt die Abläufe und führt sie über Skills aus. Sie arbeitet in denselben Tools wie die Menschen. Sie hält sich an
klare Regeln für Rechte und Freigaben. Und neue Erkenntnisse fließen über die Lernschleife zurück ins System. Am Anfang
prüft dabei ein Mensch jede Verbesserung, automatisch läuft das erst später.

## So fängst du an

1. **Mit deiner KI durch das Setup:** Lade dieses Repository als ZIP herunter (oben auf dieser Seite „Code“ › „Download
   ZIP“), lade es in einem normalen Chat deiner KI hoch und füg den [Start-Prompt](START-PROMPT.md) ein. Die KI führt dich
   Schritt für Schritt durch Agent, erste Skills und erstes Wissen. Der eigentliche Agent entsteht separat auf deiner
   Plattform; das ZIP lädst du nie in den Agenten.
2. **Selbst Schritt für Schritt:** [Schritt 1: Agent einrichten](anleitung/schritt-1-agent-einrichten.md),
   [Schritt 2: Erste Skills](anleitung/schritt-2-erste-skills.md), [Schritt 3: Wissen eintragen](anleitung/schritt-3-wissen-eintragen.md).
   Hast du schon einen Agenten: [Wissensbasis nachrüsten](anleitung/update-wissensbasis-nachruesten.md).
3. **In die echte Abteilung bringen:** [Vorgehen](VORGEHEN.md) mit Rollen, Wissensbasis, Skills-Workshop und Lernschleife.

**Was deine Plattform können muss:** einen Agenten mit eigenen Anweisungen, den das ganze Team nutzt; Wissensdateien, die
du beim Agenten hochlädst oder über einen verbundenen Ordner bereitstellst; Skills, die der Agent bei Bedarf lädt; und
Integrationen zu euren Systemen. Das können zum Beispiel [Langdock](tools/langdock.md), [Claude](tools/claude.md),
[ChatGPT](tools/chatgpt.md) und [Microsoft Copilot](tools/copilot.md). Die Menüpunkte heißen je Plattform anders, das
Prinzip bleibt gleich.

## Wo du anfängst

Ein junges, KI-natives Unternehmen kann sich schnell umbauen. Ein gewachsenes Unternehmen nicht. Deshalb baust du das
Betriebssystem am besten nicht für die ganze Firma auf einmal, sondern Bereich für Bereich. In einer Abteilung kommen
Wissen, Regeln und Verantwortung ganz natürlich zusammen. Jede Person behält daneben ihr eigenes Wissen und ihre eigenen
Skills. Ein übergreifender Agent, der die Bereiche zusammen steuert, ist der Schritt danach.

![Je Abteilung ein eigenes Betriebssystem, darunter die persönlichen Systeme der Mitarbeitenden](bilder/os-je-bereich.png)

### Wann eine Abteilung bereit ist

Eine Abteilung ist ein guter Start, wenn möglichst viele dieser Punkte zutreffen:

- Das Team arbeitet schon selbstverständlich mit KI.
- Die Leitung will den Pilot und unterstützt ihn.
- Das Wissen der Abteilung ist aufgeschrieben und für KI erreichbar.
- Die Abteilung arbeitet mit Cloud-Systemen, die sich anbinden lassen (über Schnittstellen wie APIs oder MCP-Server).
- Die Abläufe sind klar, am besten aufgeschrieben.
- Mehrere Personen haben dieselbe Rolle. Dann lohnt sich jeder Skill mehrfach.

Nicht alles muss am Anfang stehen. Wie du prüfst und entscheidest, steht im [Vorgehen](VORGEHEN.md), Schritt 1.

### Die acht Stufen der KI-Nutzung

Je höher die Stufe, desto mehr Arbeit übernimmt die KI selbst. Auf den unteren Stufen fragst du und die KI antwortet.
Weiter oben arbeitet sie mit deinem Wissen, nach deinen Anleitungen und in deinen Werkzeugen. Ganz oben starten Aufgaben von
selbst, ganze Abläufe laufen durch, und das System lernt dazu.

![Die acht Stufen der KI-Nutzung](bilder/stufen-der-ki-nutzung.png)

## Was hier liegt

| Ordner | Inhalt |
| --- | --- |
| [START-PROMPT.md](START-PROMPT.md) | der Prompt, mit dem dich deine KI durch das Setup führt |
| [anleitung/](anleitung/) | die drei Schritte des Setups, das Nachrüsten der Wissensbasis, Technik-Test und Testfälle |
| [1-agent/](1-agent/README.md) bis [5-automatisierungen/](5-automatisierungen/README.md) | je Baustein: was er ist und seine Vorlagen |
| [tools/](tools/README.md) | je Plattform: so bindest du jeden Baustein dort an, mit Klickwegen und Grenzen |
| [VORGEHEN.md](VORGEHEN.md) | der Weg in die echte Abteilung, in drei Phasen |
| [bilder/](bilder/) | die Grafiken |

Die Vorlagen stammen aus dem DepartmentOS-Kurs von AI FIRST. Stellen mit ✏️ füllst du
selbst aus, Lücken stehen als [OFFEN].

Lizenz: siehe [LICENSE.md](LICENSE.md).
