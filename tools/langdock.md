# Langdock

Stand: 24.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link. Knöpfe und Felder heißen hier wie in der englischen
Doku; in der deutschen Oberfläche können sie anders heißen (deutsche Namen, wo geprüft, in Klammern).

**Kurz:** Langdock deckt alle Bausteine ab: geteilte Agenten, eine eingebaute Skill-Funktion, Ordner aus SharePoint, Google
Drive, OneDrive oder Confluence als Wissen, Integrationen mit Aktionen, die der Admin einzeln abschalten kann, und Workflows
mit Freigabeschritt. Schwierig ist, dass vieles nur in normalen Chats wirkt: Die Anweisung für alle, die persönliche
Anweisung, Pflicht-Skills und das Gedächtnis gelten nicht in Agenten-Chats. Dort hängst du alles am Agenten selbst an.

**Tarif:** Business (bis 1.000 Nutzende) oder Enterprise. Welche Funktionen (Chat, Agenten, Workflows, Skills, Gedächtnis)
für wen an sind, legt der Admin fest ([Abo](https://docs.langdock.com/en/admin/billing/subscription),
[Einrichtung](https://docs.langdock.com/en/admin/workspace/workspace-setup)).

## Agent

- **Anlegen:** Agenten › „Create agent“ (Agenten erstellen) › Editor. Die [Anweisungen des Agenten](../1-agent/anweisungen-des-agenten.md)
  kommen ins Feld „Instructions“ (Anweisungen), höchstens 50.000 Zeichen. Das [Profil](../1-agent/abteilungsprofil.md) und
  das [Governance-Handbuch](../4-governance/governance-handbuch.md) hängst du als Dateien direkt an den Agenten, nicht über
  den Wissensordner ([Agent](https://docs.langdock.com/en/using-langdock/agents/configuration)).
- **Teilen:** mit dem ganzen Workspace oder mit Gruppen und Personen, je mit Nutz- oder Bearbeitungsrecht. Die Anweisungen
  ändern kann nur, wer Bearbeitungsrecht hat.
- **Mit wessen Konto der Agent arbeitet:** Verbindungen gehören der Person und lassen sich nicht teilen. Im Agenten nutzt jede
  Person, die gerade schreibt, ihr eigenes Konto; hat sie keins, wird sie aufgefordert, sich zu verbinden. Ausnahme: Am
  Agenten ist eine „preselected connection“ gesetzt, dann handeln alle mit diesem Konto
  ([Verbindungen](https://docs.langdock.com/en/using-langdock/integrations/connections)).
- **Modell:** Für Aufbau und lange Abläufe ein starkes Modell wählen. Standardmäßig sind nur Modelle an, die in der EU
  laufen; neue Modelle kommen dort oft erst Wochen später an ([Modelle](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/model-availability)).
- **Was im Agenten nicht wirkt:** die Anweisung für alle („Company description“), die persönliche Anweisung und das
  Gedächtnis. Sie gelten nur in normalen Chats ([Workspace](https://docs.langdock.com/en/admin/workspace/workspace),
  [Persönlich](https://docs.langdock.com/en/using-langdock/account/custom-instructions)).

## Skills

- **Anlegen:** Plugins › „Create“ (Erstellen) › „Skill“: Name, Beschreibung und Anweisungen in die drei Felder, oder
  „Upload a skill“ (skill hochladen) mit einer `.md`-Datei oder einer ZIP mit `SKILL.md`
  ([Anlegen](https://docs.langdock.com/en/using-langdock/skills/creating-skills)).
- **Anhängen:** Agent › „Skills“ › „Add skill“. Ein neuer Skill hängt nicht von selbst am Agenten. Lädst du eine neue
  Fassung hoch, lösch vorher die alte, sonst stehen beide unter demselben Namen in der Auswahl.
- **Grenzen:** Name 64, Beschreibung 1.024, Anweisungen 50.000 Zeichen; je Person höchstens 30 aktive Skills. Hängt an einem
  Skill eine Integration, sind deren Aktionen aktiv, sobald der Skill greift, auch sendende
  ([Integrationen](https://docs.langdock.com/en/using-langdock/skills/skills-integrations)).
- **Feedback-Log:** eine Tabelle (Google Sheets, Excel auf SharePoint), die du über eine Integration mit Schreibrecht nur
  auf diese Tabelle anbindest.
- **Testen:** Agent › Tab „Evals“ › „New test set“, Fälle einzeln oder als CSV. Standard ist „Dry run“: Aktionen werden nur
  aufgezeichnet, nicht ausgeführt. Nur einzelne Nachrichten, keine Gespräche ([Evals](https://docs.langdock.com/en/using-langdock/agents/agent-evals)).

## Wissensbasis

- **Wissensordner verbinden:** Agent › „Folders“ (Ordner) › „Add folders“, aus SharePoint, Google Drive, OneDrive oder
  Confluence Cloud. Geändert wird in der Ablage, nicht in Langdock. Höchstens 5 Ordner je Agent und 5.000 Dateien je Ordner
  ([Ordner-Abgleich](https://docs.langdock.com/en/using-langdock/guides/integrations/folder-sync)).
- **Abgleich:** einmal am Tag, sofort nur über „Refresh“ am Ordner. Der erste Abgleich kann bis zu einer Stunde dauern.
- **Rechte je Person:** Langdock prüft bei jeder Anfrage mit der Verbindung der fragenden Person, ob sie die Datei lesen
  darf. Jede Person braucht eine eigene Verbindung; was sie im Quellsystem nicht lesen darf, findet der Agent für sie nicht.
  Der Abgleich läuft über die Verbindung der Person, die den Ordner angehängt hat; verlässt sie den Workspace, hört er auf.
- **Ganze Dateien und Tabellen:** Der Ordner liefert Textdateien abschnittsweise. Für den kontext-index, ganze Dateien und
  das Schreiben braucht der Agent zusätzlich eine Datei-Integration und eine Tabellen-Integration (zum Beispiel Google
  Drive und Google Sheets oder SharePoint und Excel).
- **Ohne Ablage:** Library › Folders › „Create knowledge base“ und Dateien hochladen. Höchstens 1.000 Dateien, keine
  Tabellen, kein Abgleich ([Knowledge base](https://docs.langdock.com/en/using-langdock/library/knowledge-bases)).

## Governance

Alles im Workspace stellt ein Workspace-Admin ein. Die Bestätigung je Aktion stellt, wer den Agenten bearbeitet.

- **Rot (nie):** Workspace settings › Integrations › Integration wählen › „Scopes and Action Access“ › „Action view“. Jede
  Aktion aus, die sendet, teilt, einlädt oder veröffentlicht ([Aktionen sperren](https://docs.langdock.com/en/admin/manage-integrations/manage-action-access)).
- **Löschen:** „Enable delete actions“ aus. Dann bleibt jede Aktion der Klasse „Delete“ für alle aus, auch für Admins und
  später neu dazukommende ([Löschen sperren](https://docs.langdock.com/en/admin/manage-integrations/manage-action-level-scopes)).
- **Neue Aktionen:** „New actions enabled by default“ aus, dann bleibt jede neue Aktion aus, bis du sie geprüft hast.
- **Gelb (Freigabe):** Im Agenten je Aktion „requires confirmation“; standardmäßig an. Die Person sieht die Eingaben vorher
  und klickt „Confirm“. Das ist eine Rückfrage, keine Sperre ([Bestätigung](https://docs.langdock.com/en/using-langdock/guides/integrations/using-integrations)).
  Werkzeuge von MCP-Servern fragen standardmäßig nicht, das schaltest du je Werkzeug ein.
- **Geteilte Agenten:** keine „preselected connection“ für schreibende Aktionen, sonst handeln alle mit dem hinterlegten Konto.
- **Datenschutz:** Anwendung und die meisten Modelle laufen in der EU. Der Vertrag zur Auftragsverarbeitung ist Teil der
  Nutzungsbedingungen. Laut Anbieter werden Kundendaten nie zum Training genutzt. Modelle mit „Extended data retention“
  speichern Ein- und Ausgaben bis zu 30 Tage beim Modellanbieter ([Sicherheit](https://langdock.com/security),
  [Rechtliches](https://docs.langdock.com/en/admin/compliance-and-governance/legal-compliance)).

## Automatisierungen

- **Workflows:** neuer Workflow mit Auslöser „Scheduled“ (Zeitplan) oder „Integration“ (zum Beispiel neue Mail, neue Datei),
  Schritt „Agent“ mit „Use existing agent“. Freigabe: Schritt „User input“ mit Typ „Approval“ oder „Human in the loop“ an
  einem Schritt „Action“ ([Freigabe](https://docs.langdock.com/en/using-langdock/workflows/fundamentals/human-in-the-loop),
  [Zeitplan](https://docs.langdock.com/en/using-langdock/workflows/nodes/triggers/scheduled-trigger)).
- **Testen:** erst „Test run“ im Entwurf; echte Auslöser greifen erst nach „Deploy“ mit aktivem Workflow. Die KI-Nutzung in
  Workflows wird nach Verbrauch abgerechnet ([Preise](https://docs.langdock.com/en/admin/billing/pricing)).
- **Einfacher Fall:** Seitenleiste „Scheduled“ › „New task“ mit Agent, höchstens 10 je Person
  ([Geplante Aufgaben](https://docs.langdock.com/en/using-langdock/chat/scheduled)).
- An einen Agenten gehängte Workflows starten mit „Always allow“; auf „Needs approval“ stellen.

## Setup mit dem Start-Prompt

Lade das ZIP dieses Repositorys in einem **normalen Chat** hoch (nicht im Agenten) und füg den
[Start-Prompt](../START-PROMPT.md) ein. Lässt der Chat die ZIP nicht zu, entpack sie und lade die Dateien einzeln hoch. Die
KI führt dich durch Agent, erste Skills und Wissen; alles Weitere kommt in den Agenten oder den Wissensordner.
