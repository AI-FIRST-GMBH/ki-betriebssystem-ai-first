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

## Einrichten Schritt für Schritt

Die Reihenfolge folgt dem [Ablauf](../ablauf-fuer-die-ki.md). Details stehen in den Abschnitten weiter unten.

1. **Vorher einschalten (Workspace-Admin).**
   - Agenten: Unter Product Access Control legt der Admin je Produkt (Chat, Agenten, Workflows) fest, wer es nutzen darf.
     In den Agent-Einstellungen schaltet er „Create & work with files“ an; nur dann können Agenten Tabellen auswerten
     und Dateien bearbeiten ([Einrichtung](https://docs.langdock.com/en/admin/workspace/workspace-setup),
     [Agent](https://docs.langdock.com/en/using-langdock/agents/configuration)).
   - Skills: Die Zeile „Skills“ im Agenten erscheint nur, wenn Skills im Workspace an sind
     ([Agent](https://docs.langdock.com/en/using-langdock/agents/configuration)). [OFFEN: wo der Admin Skills für den
     Workspace einschaltet, nennt die Doku nicht]
   - Integrationen: Eingebaute Integrationen sind standardmäßig für den ganzen Workspace an
     ([Zugriff](https://docs.langdock.com/en/admin/manage-integrations/manage-action-access)). Für Excel, OneDrive,
     Outlook und SharePoint muss vorher ein Microsoft-Admin in Microsoft Entra einmal zustimmen („Grant admin consent“).
     Bis dahin kann sich niemand verbinden ([Microsoft](https://docs.langdock.com/en/admin/manage-integrations/integration-setup-guides/microsoft)).
   - Ordner-Abgleich: braucht die passende Integration im Workspace und die Rollen-Berechtigung „Attach integration
     folders“ (Integration Ordner anhängen) unter Settings › Roles › Files; Standard: alle Rollen
     ([Ordner-Abgleich](https://docs.langdock.com/en/using-langdock/guides/integrations/folder-sync),
     [Rechte](https://docs.langdock.com/en/admin/workspace/permissions)).
2. **Agent anlegen.** Seitenleiste Agents › „Create agent“ (Agenten erstellen). Es öffnet sich der Agent Builder; mit
   „Go to editor“ (Zum Editor) kommst du in den Editor. Die [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md)
   kommen ins Feld „Instructions“ (Anweisungen), höchstens 50.000 Zeichen; die Vorlage passt ohne Kürzen. Änderungen sind
   erst ein Entwurf: Oben „Create“ (Erstellen) macht die erste Fassung aktiv, danach „Update“ (Aktualisieren)
   ([Integrationen nutzen](https://docs.langdock.com/en/using-langdock/guides/integrations/using-integrations),
   [Agent](https://docs.langdock.com/en/using-langdock/agents/configuration)).
3. **Profil und Governance-Handbuch anhängen.** Im Editor in der Zeile „Files“ (Dateien) vom Rechner oder aus einer
   Integration hochladen, höchstens 50 Dateien. Eine hochgeladene Datei ersetzt du von Hand; eine Datei aus einer
   Integration gleicht sich täglich ab ([Agent](https://docs.langdock.com/en/using-langdock/agents/configuration),
   [Dateien am Agenten](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/knowledge-folders-and-direct-attachments)).
4. **Integrationen verbinden.**
   - Für Dateien: Microsoft SharePoint, Microsoft OneDrive, Google Drive. Für Tabellen: Microsoft Excel, Google Sheets
     ([Verzeichnis](https://docs.langdock.com/en/using-langdock/integrations/integration-directory)). Nimm das Paar, das
     zu eurer Ablage passt: SharePoint und Excel oder Google Drive und Google Sheets.
   - Passende Aktionen laut Doku: SharePoint „Download file“, „List files in folder“, „Upload file“, „Move file“,
     „Create folder“ ([SharePoint](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/sharepoint)).
     Excel „Get table rows“, „Get range“, „Add table row“, „Update cells“, „Update table row“
     ([Excel](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/excel)). Google Drive:
     Dateien suchen, Ordner durchsehen, herunterladen, neue Dateien hochladen. Google Sheets: lesen, suchen, Zeilen anlegen
     und ändern ([Verzeichnis](https://docs.langdock.com/en/using-langdock/integrations/integration-directory)). [OFFEN:
     genaue Aktionsnamen für Google Drive und Google Sheets]
   - Am Agenten: Zeile „Integrations“ (Integrationen) › „Add integration“ (Integration hinzufügen), Aktion suchen und
     wählen ([Agent](https://docs.langdock.com/en/using-langdock/agents/configuration)). Bei jeder Aktion die Standardwahl
     lassen: Jede Person nutzt ihr eigenes Konto. Nicht „No, all users should use the same, preselected connection“ wählen,
     vor allem nicht bei schreibenden Aktionen ([Verbindungen](https://docs.langdock.com/en/using-langdock/integrations/connections)).
   - Eigenes Konto: Jede Person verbindet sich selbst, unter Plugins › Integration › „Install“ (Installieren) oder beim
     ersten Aufruf einer Aktion. Testen kannst du im normalen Chat mit `@` und dem Namen der Integration
     ([Integrationen](https://docs.langdock.com/en/admin/manage-integrations/integrations-guide)). Die Verbindung handelt
     immer mit den Rechten dieser Person ([Verbindungen](https://docs.langdock.com/en/using-langdock/integrations/connections)).
   - Bestätigung je Aktion: Nach dem Hinzufügen stellst du ein, ob die Aktion vorher bestätigt werden muss; standardmäßig
     ja. Lesen ohne Bestätigung, Anlegen, Ändern und Löschen mit Bestätigung
     ([Integrationen nutzen](https://docs.langdock.com/en/using-langdock/guides/integrations/using-integrations)).
   - Schreibrecht nur auf kontext-index, kontext-log und Feedback-Log: Häng nur die Tabellen-Aktionen an, die diese drei
     Tabellen brauchen, und gib in der Ablage nur dort Bearbeitungsrecht. Excel verlangt für alle Aktionen, auch zum
     Lesen, die Berechtigung `Files.ReadWrite.All` ([Excel](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/excel)).
     [OFFEN: eine Einstellung, die eine Integration in Langdock auf einzelne Dateien begrenzt, nennt die Doku nicht]
   - Weitere Systeme: Mail über Microsoft Outlook Email oder Gmail, CRM über HubSpot, Salesforce, Pipedrive oder
     Microsoft Dynamics 365. Alle melden sich mit dem eigenen Konto der Person an
     ([Verzeichnis](https://docs.langdock.com/en/using-langdock/integrations/integration-directory)). Am Agenten genauso
     wie oben. Bei Outlook nur „Create draft“, „Update draft“ und lesende Aktionen anhängen; „Send email“, „Send reply“,
     „Send draft“ und „Forward email“ schaltet der Admin aus (siehe Schritt 7)
     ([Outlook](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/outlook-email)).
5. **Wissensordner verbinden.** Im Editor Zeile „Folders“ (Ordner) › „Add folders“ (Ordner hinzufügen), Ordner nach Namen
   suchen oder einen SharePoint-Link einfügen, dann „Attach folder“. Dafür brauchst du Bearbeitungsrecht am Agenten
   ([Ordner-Abgleich](https://docs.langdock.com/en/using-langdock/guides/integrations/folder-sync)). Mehr unter
   Wissensbasis.
6. **Skills anlegen und anhängen.** Seitenleiste „Plugins“ › „Erstellen“ › „Skill“. Im Fenster „Neuer Skill“ wählst du
   „skill-Anweisungen schreiben“ oder „skill hochladen“. Einen eigenen Punkt „Skills“ gibt es in der Seitenleiste nicht
   (geprüft in der deutschen Oberfläche am 24.11.2026; die Doku beschreibt den Weg anders:
   [Anlegen](https://docs.langdock.com/en/using-langdock/skills/creating-skills)). Dann im Agenten Abschnitt „Skills“ ›
   „Skill hinzufügen“ und „Update“ (Aktualisieren)
   ([Skills](https://docs.langdock.com/en/using-langdock/skills/introduction)).
7. **Aktionen abschalten.** Sendende, teilende und löschende Aktionen schaltet der Admin für alle aus, siehe Governance.
8. **Testen.** Erst den [Technik-Test](../ablauf-fuer-die-ki.md) (Schritt 4) mit einer Test-.md in einem echten
   Agenten-Chat, dann die Testfälle. Der Tab „Evals“ zeichnet Aktionen im „Dry run“ nur auf und führt sie nicht aus;
   Schreiben prüfst du also im echten Chat ([Evals](https://docs.langdock.com/en/using-langdock/agents/agent-evals)).

## Agent

- **Anlegen:** Agenten › „Create agent“ (Agenten erstellen) › Editor. Die [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md)
  kommen ins Feld „Instructions“ (Anweisungen), höchstens 50.000 Zeichen. Das [Profil](../1-agent/vorlage-profil.md) und
  das [Governance-Handbuch](../4-governance/vorlage-governance-handbuch.md) hängst du als Dateien direkt an den Agenten, nicht über
  den Wissensordner ([Agent](https://docs.langdock.com/en/using-langdock/agents/configuration)).
- **Teilen:** mit dem ganzen Workspace oder mit Gruppen und Personen, je mit Nutz- oder Bearbeitungsrecht. Die Anweisungen
  ändern kann nur, wer Bearbeitungsrecht hat.
- **Mit wessen Konto der Agent arbeitet:** Verbindungen gehören der Person und lassen sich nicht teilen. Im Agenten nutzt jede
  Person, die gerade schreibt, ihr eigenes Konto; hat sie keins, wird sie aufgefordert, sich zu verbinden. Ausnahme: Am
  Agenten ist eine „preselected connection“ gesetzt, dann handeln alle mit diesem Konto
  ([Verbindungen](https://docs.langdock.com/en/using-langdock/integrations/connections)).
- **Modell:** Für Aufbau und lange Abläufe ein starkes Modell wählen. Du stellst es am Knopf „Auto“ um: im Chat neben
  dem Eingabefeld, im Agenten-Editor im Feld „Anweisungen“. „Auto“ heißt, Langdock wählt selbst. Modelle, die euer Tarif
  nicht enthält, stehen in der Liste, lassen sich aber nicht wählen (geprüft am 24.11.2026). Standardmäßig sind nur
  Modelle an, die in der EU laufen; neue Modelle kommen dort oft erst Wochen später an ([Modelle](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/model-availability)).
- **Was im Agenten nicht wirkt:** die Anweisung für alle („Company description“), die persönliche Anweisung und das
  Gedächtnis. Sie gelten nur in normalen Chats ([Workspace](https://docs.langdock.com/en/admin/workspace/workspace),
  [Persönlich](https://docs.langdock.com/en/using-langdock/account/custom-instructions)).

## Skills

- **Anlegen:** Seitenleiste „Plugins“ › „Erstellen“ › „Skill“ › „skill-Anweisungen schreiben“: Name, Beschreibung und
  Anweisungen in die Felder. Oder „skill hochladen“ mit einer `SKILL.md` oder einer ZIP mit `SKILL.md`. Die Doku nennt
  den Weg noch anders; so steht er am 24.11.2026 in der deutschen Oberfläche
  ([Anlegen](https://docs.langdock.com/en/using-langdock/skills/creating-skills)).
- **Anhängen:** Agent › Abschnitt „Skills“ › „Skill hinzufügen“. Ein neuer Skill hängt nicht von selbst am Agenten. Lädst du eine neue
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
- **Ganze Dateien und Tabellen:** Der Ordner liefert Textdateien abschnittsweise. Tabellen im Ordner (XLSX, CSV, Google
  Sheets) liest der Agent ganz ([Ordner-Abgleich](https://docs.langdock.com/en/using-langdock/guides/integrations/folder-sync)).
  Für ganze Textdateien und für das Schreiben braucht der Agent zusätzlich eine Datei-Integration und eine
  Tabellen-Integration (zum Beispiel Google Drive und Google Sheets oder SharePoint und Excel).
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

## Was hier nicht geht und was du stattdessen tust

- **Anweisung für alle, persönliche Anweisung, Pflicht-Skills und Gedächtnis wirken nicht im Agenten.** Häng alles, was
  gelten soll, am Agenten selbst an ([Skills](https://docs.langdock.com/en/using-langdock/skills/introduction)).
- **Datei an derselben Stelle ersetzen:** Die Aktionslisten von SharePoint und OneDrive nennen „Upload file“, aber keine
  Aktion zum Ersetzen ([SharePoint](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/sharepoint),
  [OneDrive](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/onedrive)). [OFFEN: ob
  „Upload file“ eine bestehende Datei mit gleichem Link überschreibt] Das klärt der Technik-Test; schlägt er fehl, gibt
  der Skill die neue Fassung aus und der Besitzer ersetzt die Datei.
- **OneDrive schreibt nur ins persönliche OneDrive.** „Upload file“ der OneDrive-Integration erreicht keine Team-Ablagen.
  Liegt der Wissensordner auf SharePoint, nimm die SharePoint-Integration
  ([OneDrive](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/onedrive)).
- **Verschieben ins Archiv:** SharePoint hat „Move file“, die OneDrive-Liste keine Verschiebe-Aktion. [OFFEN: Verschieben
  mit Google Drive] Sonst verschiebt der Besitzer selbst.
- **Schreibrecht auf einzelne Tabellen:** [OFFEN: Langdock-Einstellung dafür] Stattdessen Rechte in der Ablage setzen und
  nur die nötigen Aktionen anhängen (Schritt 4).
- **Tabellen in einer Knowledge base:** gehen nicht. Nimm den Ordner-Abgleich oder häng die Tabelle direkt an den Agenten
  ([Dateitypen](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/supported-file-types)).
- **Gespräche in Evals:** nur einzelne Nachrichten. Gespräche und echtes Schreiben testest du im Agenten-Chat.

## Der Start in Langdock

Wie du startest, steht in [Schritt 0](../0-START-HIER.md): den [Ablauf](../ablauf-fuer-die-ki.md) und diese Seite in
einem **normalen Chat** hochladen (nicht im Agenten), dann den Start-Prompt abschicken. Für Langdock gilt dabei:

- **ZIP im Chat:** Die Doku nennt ZIP-, TAR-, 7Z- und RAR-Uploads nur für Agenten
  ([Dateitypen](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/supported-file-types)). [OFFEN: ob ein
  normaler Chat eine ZIP annimmt] Lässt der Chat sie nicht zu, entpack sie und lade die Dateien einzeln hoch: zuerst den
  Ablauf und diese Seite. Im Web gehen bis zu 50 Dateien je Nachricht, am Handy 5
  ([Dateilimits](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/file-limit)).
- **Klickwege nachfragen:** Fehlt hier ein Klickweg oder wirkt er veraltet, fragt die KI den eingebauten Skill „Platform
  Help“. Er beantwortet Fragen zur Nutzung von Langdock, ist in normalen Chats ohne Installation aktiv und zählt nicht
  gegen die 30 aktiven Skills. In einem Agenten-Chat wirkt er nur, wenn du ihn anhängst
  ([System Skills](https://docs.langdock.com/en/using-langdock/skills/system-skills)).
