# ChatGPT

Stand: 24.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link.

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

## Einrichten Schritt für Schritt

Die Reihenfolge folgt der Anleitung: [Schritt 1](../anleitung/schritt-1-agent-einrichten.md),
[Schritt 2](../anleitung/schritt-2-erste-skills.md), [Schritt 3](../anleitung/schritt-3-wissen-eintragen.md) und der
[Technik-Test](../anleitung/technik-test-und-testfaelle.md). Details stehen in den Abschnitten weiter unten. Knöpfe
heißen hier wie in der englischen Doku.

**Welcher Ort für den geteilten Agenten:** In Business und Enterprise gibt es drei Kandidaten.

- **Workspace Agent (empfohlen):** Er hat alles an einem Ort, was die Anleitung braucht: Anweisungen, Dateien (bis
  512 MB je Datei, 10 GB je Agent), angehängte Skills, Apps mit Schreibaktionen und Rückfrage je Aktion, Zeitpläne und
  Teilen mit Gruppen
  ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).
  Seit 21.05.2026 allgemein verfügbar in Business, Enterprise und Edu
  ([Release Notes Business](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes)). Achtung:
  Läufe kosten Credits nach Tokens; ein typischer Lauf mit GPT-5.6 braucht laut Preisliste 5 bis 25 Credits, aus
  demselben Topf wie Work, Codex, Excel und PowerPoint. Ein Business-Sitz nutzt zuerst die enthaltenen Grenzen
  ([Preisliste](https://help.openai.com/en/articles/11481834-chatgpt-rate-card-business-enterpriseedu-credit-based-pricing)).
- **Geteiltes Projekt (Rückfallweg):** ohne Credits, aber höchstens 40 Dateien, und Skills hängst du nicht fest an. Nimm
  es, wenn Workspace Agents bei euch aus sind oder ihr keine Credits wollt. Die Schritte dafür stehen jeweils dabei.
- **GPT: nicht mehr neu bauen.** OpenAI stellt eigene GPTs ein; der Standard-Termin ist der 11.12.2026. In betroffenen
  Enterprise-Workspaces geht seit 26.10.2026 kein neues GPT mehr
  ([GPT anlegen](https://help.openai.com/en/articles/8554397-creating-a-gpt)).

1. **Vorher einschalten (Admin oder Besitzer des Workspaces).**
   - Workspace Agents: In Business waren sie zum Start an, in Enterprise zum Start aus
     ([Release Notes Business](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes),
     [Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).
     Die Rollen-Schalter heißen „Enable agents“, „Enable agent building“, „Enable agent publishing“ und „Enable agent
     publishing with agent-owned connections“. In Enterprise liegen Rollen unter Workspace settings › Permissions &
     roles
     ([Rollen](https://help.openai.com/en/articles/11750701-managing-feature-access-with-role-based-access-control-in-chatgpt)).
     [OFFEN: wo Business diese Schalter zeigt]
   - Skills: In Enterprise und Edu unter Permissions & roles „Enable skills“, „Enable skill uploading“, „Share skills“,
     „Publish skills to workspace“, „Enable skills installing“
     ([Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)).
   - Apps: Admin Console (admin.openai.com) › Plugins › Plugin wählen › Actions. Lese- und Schreibaktionen einzeln
     einschalten. In Business sind Apps anfangs an, in Enterprise und Edu aus
     ([Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)).
     Schreibaktionen in Google- und Microsoft-Apps schaltet der Admin je App frei; ältere Workspaces haben dafür
     Workspace settings › Apps › Manage actions
     ([Release Notes Business](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes)).
   - Google Drive: Die Google-Drive-Aktionen sind in Business anfangs an, in Enterprise und Edu aus
     ([Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)).
     Zum Schreiben braucht die App den vollen Drive-Zugriff im Google-Admin
     ([Google Drive](https://help.openai.com/en/articles/10929079-google-drive-app-and-setup-in-chatgpt)).
   - SharePoint: Verlangt eure Firma das, stimmt ein Microsoft-Entra-Admin den Rechten einmal zu; vorher kann sich
     niemand verbinden ([SharePoint](https://help.openai.com/en/articles/12143177-sharepoint-app-in-chatgpt)).
   - Nur für den Projekt-Weg: Workspace settings › Permissions & roles › Projects, „Create and manage projects“ und in
     Enterprise „Share projects“ ([Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).
2. **Agent anlegen und Anweisungen einfügen.** Seitenleiste Agents › „Create“ › „Start blank“ (oder die Aufgabe
   beschreiben) › Plan prüfen › „Build this agent“. Im Builder Name, Beschreibung und Anweisungen eintragen: Die
   [Anweisungen des Agenten](../1-agent/anweisungen-des-agenten.md) kommen ins Feld für die Anweisungen. Zum Schluss
   „Create“
   ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).
   Teilen: „Share“ › Person oder Gruppe suchen › „Can chat“ (Team) oder „Can edit“ (Pflegende) › „Send invite“.
   - Zeichengrenze: [OFFEN: weder für die Anweisungen eines Workspace Agents noch für Projekt-Anweisungen nennt die Doku
     eine Grenze] Die leere Vorlage hat rund 8.000 Zeichen. Füg den ganzen Block ein, speichere und prüf, ob das Ende
     (Abschnitt „Wichtige Regeln“) noch da ist.
   - Kürzungsregel, falls das Feld den Text ablehnt oder abschneidet: zuerst den Abschnitt „## Dateien und
     konkurrierende Skills“ streichen (893 Zeichen). Die Ampel (Ausführung, Punkt „Governance-Ampel einhalten“) und „##
     Wichtige Regeln“ streichst du nie.
   - Projekt-Weg: Seitenleiste „New project“ › Name. Anweisungen über ••• › „Project settings“. Teilen über „Share“ ›
     Personen oder Gruppen › Zugriff „chat“ oder „edit“ › „Invite“
     ([Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).
3. **Profil und Governance-Handbuch als Dateien.** Im Builder Abschnitt „Files“ › „+ Add“, beide Dateien hochladen
   ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).
   Projekt-Weg: Dateien ins Projekt laden; höchstens 40 Dateien je Projekt, je Upload höchstens 10. Profil,
   Governance-Handbuch und jede weitere Datei zählen mit
   ([Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).
4. **Integrationen verbinden.**
   - Belegte Apps für Dateien und Tabellen: Google Drive (Docs, Sheets und Slides laufen über diese eine App) und
     SharePoint (auch OneDrive für Arbeit oder Schule, nicht das private OneDrive)
     ([Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps),
     [SharePoint](https://help.openai.com/en/articles/12143177-sharepoint-app-in-chatgpt)). Eine eigene Excel-App nennt
     die Doku nicht; SharePoint findet .xlsx- und .csv-Dateien in der Suche.
   - Schreiben: Google Drive kann Dateien anlegen, ändern, verschieben, teilen und löschen
     ([Google Drive](https://help.openai.com/en/articles/10929079-google-drive-app-and-setup-in-chatgpt)). SharePoint
     kann Ordner anlegen, Dateien hochladen oder ändern und Freigabelinks verwalten
     ([SharePoint](https://help.openai.com/en/articles/12143177-sharepoint-app-in-chatgpt)). [OFFEN: ob eine App eine
     einzelne Tabellenzeile anhängt oder eine Zelle ändert] Das klärt der Technik-Test.
   - Am Agenten: Builder Abschnitt „Tools“ › „+ Add tool“ › App wählen. Je App die Kontoart wählen: „End-user account“
     (jede Person meldet sich mit ihrem Konto an) oder „Agent-owned account“ (eine geteilte Verbindung; die Doku
     empfiehlt dafür ein Dienstkonto)
     ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).
     Nimm „End-user account“, dann gelten die Rechte jeder Person in der Ablage.
   - Bestätigung: Unter „Manage write actions“ steht Schreiben standardmäßig auf „Always ask“. Lass es so. „Never ask“
     und „Custom“ gibt es nur, wo die App es zulässt. „Action constraints“ engen Aktionen weiter ein, zum Beispiel Mails
     nur an eine Domain
     ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).
   - Projekt- und Chat-Weg: App über **+** im Chat wählen oder beim Namen nennen
     ([Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)). Jede Person verbindet ihr eigenes
     Konto ([Google Drive](https://help.openai.com/en/articles/10929079-google-drive-app-and-setup-in-chatgpt),
     [SharePoint](https://help.openai.com/en/articles/12143177-sharepoint-app-in-chatgpt)). Wann ChatGPT fragt, regelt
     „Plugin permissions“, siehe Governance.
   - Mail, Kalender, CRM: Belegt sind Schreibaktionen für Google- und Microsoft-Apps wie Outlook-Entwürfe und
     Kalendertermine
     ([Release Notes Business](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes)), Google
     Calendar am Workspace Agent
     ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business))
     und als CRM zum Beispiel Zoho CRM
     ([Release Notes Business](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes)). [OFFEN: ob
     es eure CRM-App gibt; im Plugin-Verzeichnis nachsehen] Senden, Löschen und Teilen schaltet der Admin aus (Schritt
     7).
5. **Wissensordner.** Leg den Ordner in Google Drive oder SharePoint an und hänge am Agenten die passende App an
   (Schritt 4). ChatGPT sucht dann live in der Ablage; der verwaltete Abgleich für Google Drive ist abgeschaltet
   ([Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)).
   Den kontext-index lädst du zusätzlich unter „Files“ hoch, damit der Agent ihn sicher findet. Projekt-Weg: im Projekt
   „Add sources“ › Google Drive oder Slack › verbinden › Link einfügen › „Add“. Laut Doku geht das in einem privaten
   Projekt, und Google-Drive-Inhalte werden dort nicht vorab abgeglichen
   ([Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)). [OFFEN: ob „Add sources“ auch in
   geteilten Projekten geht]
6. **Skills anlegen und bereitstellen.** Seitenleiste Plugins › Reiter Skills › „Create“ › „Create with chat“, „Create
   with editor“ oder „Upload from your computer“. Teilen: ••• › „Share“ mit Personen oder Gruppen, oder im Workspace
   veröffentlichen ([Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)). Am Workspace Agent im
   Abschnitt Skills einen neuen Skill anlegen, eine Skill-Datei hochladen oder einen vorhandenen wählen
   ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).
   Projekt-Weg: Skills nicht anhängbar; jede Person installiert sie unter „Shared with me“ oder „Shared by {workspace
   name}“ ([Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)). [OFFEN: ob Skills in geteilten
   Projekten von selbst greifen]
7. **Abschalten.** Sendende, teilende und löschende Aktionen schaltet der Admin für alle aus, siehe Governance.
8. **Testen.** Im Builder mit „Preview“ eine Probefrage stellen
   ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).
   Dann den [Technik-Test](../anleitung/technik-test-und-testfaelle.md) mit einer Test-.md im echten Agenten, je Fall
   ein neuer Chat. Schlägt ein Punkt fehl, gilt die Rückfallebene aus dem Technik-Test.

## Agent

- **Workspace Agent:** der empfohlene Ort, Klickwege unter „Einrichten Schritt für Schritt“. Die Punkte hier gelten für
  den Projekt-Weg und für normale Chats.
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
- **Feedback-Log:** Das [Feedback-Log](../5-lernschleife/feedback-log.csv) wird eine Tabelle in einer App (zum Beispiel Tabelle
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
  [Automatisierungen](../docs/automatisierungen.md).
- **Grenzen:** Ereignisse nur aus Gmail, Slack und GitHub. Höchstens 10 aktive Aufgaben in Business, 15 in Enterprise;
  höchstens einmal pro Stunde. In Enterprise und Edu muss der Admin „Allow event-triggered scheduled tasks“ einschalten
  (Standard aus).
- **Kein Projektwissen:** Aufgaben in einem Projekt lesen dessen Dateien nicht. Index und Grenzen, die eine Aufgabe
  braucht, gehören in ihren Auftrag.
- **Skills in Aufgaben:** Bis das geklärt ist, schreibst du die Anleitung eines Skills direkt in den Prompt der Aufgabe.
  [OFFEN: ob eine geplante Aufgabe einen Skill nutzen kann]
- **Alternative:** Workspace Agents mit eigenem Zeitplan
  ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).

## Was hier nicht geht und was du stattdessen tust

- **Zeile in Index, Log oder Feedback-Log anhängen:** Die Doku nennt für Google Drive und SharePoint nur Aktionen an
  ganzen Dateien ([Google Drive](https://help.openai.com/en/articles/10929079-google-drive-app-and-setup-in-chatgpt),
  [SharePoint](https://help.openai.com/en/articles/12143177-sharepoint-app-in-chatgpt)). [OFFEN: ob der Agent genau eine
  Zeile anhängt oder eine Zelle ändert] Schlägt das im Technik-Test fehl, gibt der Skill die neue Zeile aus, und der
  Besitzer trägt sie ein.
- **Schreibrecht nur auf einzelne Tabellen:** Eine Einstellung je Datei beschreibt die Doku nicht; „Action constraints“
  zeigen nur Beispiele wie Mails an eine Domain
  ([Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business)).
  [OFFEN: ob Action constraints auf einzelne Dateien gehen] Stattdessen regelst du es in der Ablage: Mit „End-user
  account“ darf der Agent nur, was die Person dort darf. Mit „Agent-owned account“ gibst du dem Dienstkonto
  Bearbeitungsrecht nur auf die drei Tabellen und den Wissensordner; dann ist der Besitzer-Check im Chat nur eine
  Selbstauskunft (siehe [Technik-Test](../anleitung/technik-test-und-testfaelle.md)).
- **Ganze Dateien lesen:** Die Doku sagt nicht, ob ChatGPT eine Datei aus Google Drive oder SharePoint ganz liest. Dass
  es einen Dateinamen findet, heißt nicht, dass es den Inhalt geholt hat
  ([Google Drive](https://help.openai.com/en/articles/10929079-google-drive-app-and-setup-in-chatgpt)). Den
  kontext-index legst du deshalb zusätzlich als Datei am Agenten ab (Rückfallebene im Technik-Test).
- **Excel auf SharePoint direkt ändern:** [OFFEN: ob die SharePoint-App eine .xlsx-Datei an Ort und Stelle ändert] Sonst
  gibt der Skill die neue Zeile oder Fassung aus, und der Besitzer trägt sie ein.
- **Privates OneDrive:** wird von der SharePoint-App nicht unterstützt; nimm OneDrive für Arbeit oder Schule
  ([SharePoint](https://help.openai.com/en/articles/12143177-sharepoint-app-in-chatgpt)).
- **Mehr als 40 Dateien im Projekt:** geht nicht. Nimm den Workspace Agent oder leg das Wissen in die Ablage und
  verbinde sie als App ([Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).
- **Geplante Aufgaben mit Projektwissen:** Aufgaben lesen keine Projektdateien. Schreib Index und Grenzen in den Auftrag
  der Aufgabe ([Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)).
- **Neues GPT:** wird eingestellt; nimm den Workspace Agent
  ([GPT anlegen](https://help.openai.com/en/articles/8554397-creating-a-gpt)).

## Setup mit dem Start-Prompt

Entpack die ZIP dieses Repositorys und lade in einem **normalen Chat** die vier Dateien aus dem Ordner `anleitung` und
diese Seite hoch. Dann füg den [Start-Prompt](../START-PROMPT.md) ein. Die KI führt dich durch Agent, erste Skills und Wissen; alles Weitere kommt in den Workspace Agent, ins geteilte Projekt
oder in die Ablage.

- **ZIP im Chat:** Laut Doku kann ChatGPT ein ZIP-Archiv öffnen und mit den Dateien darin arbeiten, wenn Data Analysis
  verfügbar ist. Was es lesen kann, hängt vom Inhalt und den Werkzeugen im Chat ab
  ([Datei-Uploads](https://help.openai.com/en/articles/8555545-file-uploads-faq)). [OFFEN: ob Data Analysis in eurem
  Workspace an ist] Liest die KI die ZIP nicht, entpack sie und lade die Dateien einzeln hoch: zuerst den Ordner
  anleitung und diese Seite, die Vorlagen dann, wenn sie gebraucht werden. Höchstens 80 Dateien alle 3 Stunden.
- **Hilfe-Seiten nachschlagen:** ChatGPT kann in Business und Enterprise im Web suchen: im Chat „View all tools“ ›
  „Search“, oder `/` tippen und „Search“ wählen
  ([Websuche](https://help.openai.com/en/articles/9237897-chatgpt-search)). In Enterprise und Edu kann der Admin die
  Websuche abschalten (Admin settings › „Web search“)
  ([Websuche Enterprise](https://help.openai.com/en/articles/10093903-chatgpt-search-for-enterprise-and-edu)). Ist sie
  an, kann die KI im Setup Klickwege auf help.openai.com nachschlagen.
