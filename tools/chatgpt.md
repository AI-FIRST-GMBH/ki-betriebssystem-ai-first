# ChatGPT

Stand: 17.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link.

**Kurz:** ChatGPT bringt alle Bausteine mit: geteilte Projekte mit Anweisung und Dateien, Skills, Apps mit fein
einstellbaren Aktionen und geplante Aufgaben. Schwierig ist, dass das Wissen an mehreren Stellen liegen muss, weil
Projektdateien auf 40 begrenzt sind und geplante Aufgaben sie nicht lesen. Dazu ändern sich Namen und Menüs oft (aus dem
App-Verzeichnis wurde im Juli 2026 das Plugin-Verzeichnis, [Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)),
prüf Klickpfade also am Link.

**Tarif:** ChatGPT Business oder ChatGPT Enterprise (bzw. Edu). Nur dort gehen Daten des Workspaces standardmäßig nicht ins
Training, und OpenAI schließt einen Vertrag zur Auftragsverarbeitung ab
([Business-Datenschutz](https://help.openai.com/en/articles/8798634-managing-data-sharing-and-privacy-in-chatgpt-business),
[Enterprise Privacy](https://openai.com/enterprise-privacy/)). Wer Daten in Europa speichern will, braucht einen neuen
Enterprise- oder Edu-Workspace (siehe Governance). Private Tarife (Free, Go, Plus, Pro) sind für echte Firmendaten nicht
gedacht.

## Agent

- **Anlegen:** ein geteiltes Projekt (Projekt anlegen › Anweisungen; teilen mit der Gruppe oder per Workspace-Link). Die
  [Anweisungen des Agenten](../1-agent/anweisungen-des-agenten.md) kommen in die Anweisungen des Projekts. Das
  [Profil](../1-agent/abteilungsprofil.md) und das [Governance-Handbuch](../4-governance/governance-handbuch.md) legst du
  als Dateien ins Projekt. Was nicht ins Feld passt, legst du als Skill ab und teilst ihn mit dem Workspace
  ([Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).
- **Grenzen:** Projekt-Anweisungen gelten nur im Projekt; Chats außerhalb kennen sie nicht. Höchstens 100 Mitwirkende je
  Projekt. [OFFEN: Zeichengrenze der Projekt-Anweisungen]
- **Anweisung für den ganzen Workspace:** Im Admin-Bereich gibt es unter **General** zusätzlich ein Feld für
  „workspace-wide instructions“ ([Release Notes Business](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes),
  [Release Notes Enterprise](https://help.openai.com/en/articles/10128477-chatgpt-enterprise-and-edu-release-notes)).
  [OFFEN: ob die workspace-wide instructions in jedem Chat wirken und wie lang sie sein dürfen]
- **Persönliche Anweisung:** Einstellungen › Personalisierung › „Enable customization“ an › Feld „Custom Instructions“.
  Höchstens 5.000 Zeichen in Business und Enterprise. Gilt sofort in allen Chats, aber nicht in geteilten Projekten
  ([Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)).
- **Was im Projekt nicht wirkt:** Geteilte Projekte nutzen keine persönlichen Anweisungen und kein Gedächtnis von
  außerhalb ([Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt),
  [Gedächtnis Business](https://help.openai.com/en/articles/9295112-memory-faq-business-version)).

## Skills

- **Anlegen:** Seitenleiste › Plugins › Reiter Skills: im Chat oder im Skill-Editor bauen oder eine Skill-Datei hochladen
  ([Vorlage](../2-skills/skill-vorlage.md)). Über ••• › Share teilst du ihn mit Personen, Gruppen oder dem Workspace.
  Aufruf mit @ oder über **+** › More; ChatGPT nimmt einen passenden Skill auch selbst
  ([Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt),
  [Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)).
- **Freischalten:** In Enterprise und Edu sind Skills standardmäßig aus (Beta). Der Admin schaltet sie unter
  **Permissions & roles** für Rollen frei, dort auch Hochladen, Teilen und Veröffentlichen. Hochgeladene Skills werden
  vorher geprüft ([Rollen](https://help.openai.com/en/articles/11750701-managing-feature-access-with-role-based-access-control-in-chatgpt)).
  [OFFEN: ob Business diese Schalter für Skills hat]
- **Feedback-Log:** Das [Feedback-Log](../2-skills/feedback-log.csv) wird eine Tabelle in einer App (zum Beispiel Tabelle
  oder Datenbank), bei der für ChatGPT nur die Aktion „anlegen“ eingeschaltet ist: Admin-Konsole › Plugins › App ›
  Aktionen › benutzerdefiniert. Das geht nur, wenn die App einzeln schaltbare Aktionen hat
  ([Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)).
  [OFFEN: welche Apps eine reine Anlege-Aktion anbieten]
- **Testen:** in einem eigenen Projekt. Das hält den Test frei vom Verlauf des Arbeits-Chats; geteilte Projekte haben
  automatisch Gedächtnis nur im Projekt. Ein temporärer Chat in der Variante ohne Personalisierung nutzt weder Gedächtnis
  noch persönliche Anweisung noch Plugins (also auch keine Apps und Skills). Für Tests, die einen Skill brauchen: Gedächtnis
  aus und ein Projekt mit Gedächtnis nur im Projekt. Die Variante wählst du vor der ersten Nachricht; im Chat lässt sie
  sich nicht mehr ändern ([Temporärer Chat](https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt),
  [Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).

## Wissensbasis

- **Grenze: höchstens 40 Dateien je Projekt** (Business, Enterprise, Edu). Profil, Governance-Handbuch und kontext-index
  zählen mit ([Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).
- **Wissensordner:** die Dateien des geteilten Projekts. Alternativ eine Ablage als App (zum Beispiel Google Drive,
  SharePoint), die ChatGPT live durchsucht.
- **kontext-index:** als Datei ins geteilte Projekt. Reichen die 40 Dateien nicht, schreibst du den Haupt-Index in die
  Projekt-Anweisungen.
- **Abgleich:** Laut Release Notes Enterprise wurde der vom Admin verwaltete Abgleich („apps with sync“) am 16.10.2026
  eingestellt; an seiner Stelle stehen die Live-Apps. Andere Hilfeseiten beschreiben ihn noch
  ([Apps mit Abgleich](https://help.openai.com/en/articles/10847137-chatgpt-synced-connectors),
  [Release Notes Enterprise](https://help.openai.com/en/articles/10128477-chatgpt-enterprise-and-edu-release-notes)).
  [OFFEN: ob das auch für Business gilt]
- **Geplante Aufgaben** lesen keine Projektdateien. Für sie schreibst du den Index in den Skill oder die Aufgabe selbst
  ([Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)).

## Governance

Was rot ist, schaltet der Admin oder Besitzer des Workspaces ab, nicht die einzelne Person. Die Ampel aus dem
[Governance-Handbuch](../4-governance/governance-handbuch.md) gehört in die Anweisungen des Agenten. Nur die technische
Sperre hält den Agenten auf.

- **Apps sind in Business anfangs an**, in Enterprise und Edu anfangs aus. Prüf deshalb in Business jede App, bevor jemand
  echte Daten nutzt ([Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)).
- **Rot (nie):** Admin-Konsole › Plugins (früher Apps) › App › Aktionen. Je App festlegen: alle Aktionen, nur lesende
  Aktionen oder eine eigene Auswahl. Sendende, löschende und teilende Aktionen aus. Manche Apps haben keine einzeln
  schaltbaren Aktionen; dann geht nur die ganze App an oder aus.
- **Neue Aktionen:** Für Aktionen, die der Anbieter später ergänzt, „nur neue lesende Aktionen“ oder „neue Aktionen aus“
  wählen.
- **Gelb (Rückfrage):** Getrennt von den Sperren regelt „Plugin permissions“ (Workspace-Einstellungen › General), wann
  ChatGPT vorher fragt; „Allow read actions“ liest ohne Frage und fragt vor jeder Änderung.
- **Eigene MCP-Server** (eigene Anbindungen): In Business legen nur Admins und Besitzer sie an und veröffentlichen sie; in
  Enterprise und Edu kann der Admin das über Rollen an Einzelne geben. ChatGPT fragt vor schreibenden Aktionen meist nach,
  verlass dich aber auf die Sperre, nicht auf die Frage ([Eigene MCP-Server](https://help.openai.com/en/articles/12584461-developer-mode-and-mcp-apps-in-chatgpt)).
- **Skills teilen:** In Enterprise und Edu unter Permissions & roles festlegen, wer Skills teilen, im Workspace
  veröffentlichen und für andere installieren darf. Festlegen, dass nur der Besitzer teilt und veröffentlicht
  ([Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)). [OFFEN: ob Business diese Schalter hat]
- **Gedächtnis:** Legt im Team fest, ob es an ist. Ob es Gedächtnis gibt, entscheidet der Workspace-Besitzer; er kann es
  für alle abschalten, jede Person auch für sich unter Einstellungen › Personalisierung. Achtung: Schaltet der Besitzer es
  für den Workspace ab, löscht das die gespeicherten Erinnerungen aller Mitglieder
  ([Gedächtnis Business](https://help.openai.com/en/articles/9295112-memory-faq-business-version)). Was dauerhaft gelten
  soll, gehört ohnehin in die Wissensbasis oder einen Skill, nicht ins Gedächtnis.
- **Datenschutz, Training:** Daten aus Business und Enterprise gehen standardmäßig nicht ins Training, auch Erinnerungen
  nicht; anders nur, wenn ihr ausdrücklich zustimmt, zum Beispiel über Feedback
  ([Enterprise Privacy](https://openai.com/enterprise-privacy/),
  [Business-Datenschutz](https://help.openai.com/en/articles/8798634-managing-data-sharing-and-privacy-in-chatgpt-business)).
- **Datenschutz, Vertrag zur Auftragsverarbeitung:** OpenAI schließt ihn für Business, Enterprise und die API ab, über ein
  Online-Formular, nicht erst auf Anfrage. Kunden aus EWR und Schweiz haben OpenAI Ireland als Vertragspartner
  ([Enterprise Privacy](https://openai.com/enterprise-privacy/), [Vertrag](https://openai.com/policies/data-processing-addendum/)).
- **Datenschutz, Datenort:** Speicherung in Europa (EWR und Schweiz) gibt es für neue Workspaces in Enterprise, Edu und
  ChatGPT for Healthcare, ohne Aufpreis; sie gilt nur für Inhalte, nicht für Konto- und Abrechnungsdaten. Business ist
  dort nicht genannt ([Datenort](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt)).
  [OFFEN: ob ein bestehender Workspace nachträglich umziehen kann] Keine Rechtsberatung.

## Automatisierungen

- **Geplante Aufgaben:** Bereich Scheduled: Aufgabe mit Zeitplan anlegen, oder ereignisgesteuert (App unter Einstellungen ›
  Apps verbinden, dann Auslöser, Bedingung und Prompt prüfen). Den Auftrag schreibst du vollständig in die Aufgabe
  ([Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)). Wann du automatisierst:
  [Automatisierungen](../5-automatisierungen/README.md).
- **Grenzen:** Ereignisse nur aus Gmail, Slack und GitHub. Höchstens 10 aktive Aufgaben in Business, 15 in Enterprise;
  höchstens einmal pro Stunde. In Enterprise und Edu muss der Admin „Allow event-triggered scheduled tasks“ einschalten
  (Standard aus).
- **Kein Projektwissen:** Aufgaben in einem Projekt lesen dessen Dateien nicht. Index und Grenzen, die eine Aufgabe
  braucht, gehören in ihren Auftrag.
- **Skills in Aufgaben:** Bis das geklärt ist, schreibst du die Anleitung eines Skills direkt in den Prompt der Aufgabe.
  [OFFEN: ob eine geplante Aufgabe einen Skill nutzen kann]
- **Alternative:** Workspace Agents mit eigenem Zeitplan
  ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).

## Setup mit dem Start-Prompt

Lade das ZIP dieses Repositorys in einem **normalen Chat** hoch und füg den [Start-Prompt](../START-PROMPT.md) ein.
[OFFEN: ob der Chat ZIP-Dateien annimmt; sonst entpacken und die Dateien einzeln hochladen] Die KI führt dich durch
Agent, erste Skills und Wissen; alles Weitere kommt ins geteilte Projekt oder in die Ablage.
