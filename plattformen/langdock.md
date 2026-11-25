# Langdock

**Hilfe mit Datum:** Diese Seite sagt, was wir über Langdock wissen. Fest ist das Konzept, nicht der Klickweg. Sieht es
bei dir anders aus, gilt die Plattform: Frag dort nach, siehe „Klickwege nachfragen“.

Stand: 24.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link. Knöpfe und Felder heißen hier wie in der englischen
Doku; in der deutschen Oberfläche können sie anders heißen. Wo wir den deutschen Namen kennen, steht er in Klammern.
Steht nur ein deutscher Name da, stammt er aus der deutschen Oberfläche.

**Kurz:** Langdock deckt alle Bausteine ab: geteilte Agenten, eine eingebaute Skill-Funktion, Ordner aus SharePoint, Google
Drive, OneDrive oder Confluence als Wissen, Integrationen mit Aktionen, die der Admin einzeln abschalten kann, und Workflows
mit Freigabeschritt. Schwierig ist, dass vieles nur in normalen Chats wirkt: Die Anweisung für alle, die persönliche
Anweisung, Pflicht-Skills und das Gedächtnis gelten nicht in Agenten-Chats. Dort hängst du alles am Agenten selbst an.

**Tarif:** Business (bis 1.000 Nutzende) oder Enterprise. Welche Funktionen (Chat, Agenten, Workflows, Skills, Gedächtnis)
für wen an sind, legt der Admin fest ([Abo](https://docs.langdock.com/en/admin/billing/subscription),
[Einrichtung](https://docs.langdock.com/en/admin/workspace/workspace-setup)).

Wie du startest, steht in [Schritt 0](../0-START-HIER.md). Die Reihenfolge gibt der [Ablauf](../ablauf-fuer-die-ki.md)
vor. Diese Seite sagt je Baustein, wo du in Langdock klickst und was dort gilt.

## Vorher klären (Admin)

- **Agenten:** Unter Product Access Control legt der Admin je Produkt (Chat, Agenten, Workflows) fest, wer es nutzen darf.
  In den Agent-Einstellungen schaltet er „Create & work with files“ an; nur dann können Agenten Tabellen auswerten und
  Dateien bearbeiten ([Einrichtung](https://docs.langdock.com/en/admin/workspace/workspace-setup)).
- **Skills:** Der Abschnitt „Skills“ im Agenten erscheint nur, wenn Skills im Workspace an sind
  ([Agent](https://docs.langdock.com/en/using-langdock/agents/configuration)).
- **Integrationen:** Eingebaute Integrationen sind standardmäßig für den ganzen Workspace an
  ([Zugriff](https://docs.langdock.com/en/admin/manage-integrations/manage-action-access)). Für Excel, OneDrive, Outlook
  und SharePoint muss vorher ein Microsoft-Admin in Microsoft Entra einmal zustimmen („Grant admin consent“). Bis dahin
  kann sich niemand verbinden ([Microsoft](https://docs.langdock.com/en/admin/manage-integrations/integration-setup-guides/microsoft)).
- **Ordner-Abgleich:** braucht die passende Integration im Workspace und die Rollen-Berechtigung „Attach integration
  folders“ (Integration Ordner anhängen) unter Settings › Roles › Files; Standard: alle Rollen
  ([Rechte](https://docs.langdock.com/en/admin/workspace/permissions)).
- **Aktionen sperren:** siehe Governance.

## Agent

- **Anlegen:** Seitenleiste Agents (Agenten) › „Create agent“ (Agenten erstellen) › „Go to editor“ (Zum Editor). Die
  [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md) kommen ins Feld „Instructions“ (Anweisungen), höchstens
  50.000 Zeichen; die Vorlage passt ohne Kürzen. Änderungen sind erst ein Entwurf: Oben „Create“ (Erstellen) macht die
  erste Fassung aktiv, danach „Update“ (Aktualisieren)
  ([Agent](https://docs.langdock.com/en/using-langdock/agents/configuration)).
- **Profil und Governance-Handbuch:** Das [Profil](../1-agent/vorlage-profil.md) und das
  [Governance-Handbuch](../4-governance/vorlage-governance-handbuch.md) hängst du als Dateien direkt an den Agenten, nicht
  über den Wissensordner: im Editor Abschnitt „Files“ (Dateien), vom Rechner oder aus einer Integration, höchstens 50
  Dateien. Eine hochgeladene Datei ersetzt du von Hand; eine Datei aus einer Integration gleicht sich täglich ab
  ([Dateien am Agenten](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/knowledge-folders-and-direct-attachments)).
- **Name:** im Editor die Felder „Name“ und „Beschreibung“ über den Anweisungen.
- **Teilen:** im Editor oben „Teilen“, mit dem ganzen Workspace oder mit Gruppen und Personen, je mit Nutz- oder
  Bearbeitungsrecht. Die Anweisungen ändern kann nur, wer Bearbeitungsrecht hat.
- **Chat mit dem Agenten:** Seitenleiste Agenten › Agent wählen, oder im Editor oben „Agent verwenden“. Für jeden
  Test einen neuen Chat öffnen.
- **Modell:** Für Aufbau und lange Abläufe ein starkes Modell wählen. Du stellst es am Knopf „Auto“ um: im Chat neben
  dem Eingabefeld, im Editor im Feld „Anweisungen“. „Auto“ heißt, Langdock wählt selbst. Modelle, die euer Tarif nicht
  enthält, stehen in der Liste, lassen sich aber nicht wählen. Standardmäßig sind nur Modelle an, die in der EU laufen;
  neue Modelle kommen dort oft erst Wochen später an
  ([Modelle](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/model-availability)).

## Integrationen

- **Welche du brauchst:** eine für Dateien (Microsoft SharePoint, Microsoft OneDrive oder Google Drive) und eine für
  Tabellen (Microsoft Excel oder Google Sheets). Nimm das Paar, das zu eurer Ablage passt
  ([Verzeichnis](https://docs.langdock.com/en/using-langdock/integrations/integration-directory)).
- **Aktionen für Dateien:**
  - Google Drive: „Search files“, „List files in folder“, „Get file“, „Upload file“, „Replace file“, „Move file“.
    „Replace file“ ersetzt den Inhalt und behält Link und Rechte; für Google Docs und Google Sheets geht es nicht.
    „Upload file“ überschreibt keine Datei mit gleichem Namen.
  - SharePoint: „Search files“, „List files in SharePoint folder“, „Get file“, „Upload file“, „Move file“. Eine Aktion
    zum Ersetzen gibt es nicht, siehe „Was hier nicht geht“
    ([SharePoint](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/sharepoint)).
- **Aktionen für Tabellen:** Excel „Get table rows“, „Get range“, „Add table row“, „Update cells“, „Update table row“
  ([Excel](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/excel)). Google Sheets:
  lesen, suchen, Zeilen anlegen und ändern.
- **Am Agenten anhängen:** im Editor Abschnitt „Integrations“ (Integrationen) › „Add integration“ (Integration
  hinzufügen), Aktion suchen und wählen. Häng nur die Aktionen an, die die Skills brauchen.
- **Mit wessen Konto der Agent arbeitet:** Verbindungen gehören der Person und lassen sich nicht teilen. Im Agenten nutzt
  jede Person, die gerade schreibt, ihr eigenes Konto und handelt mit ihren Rechten. Hat sie keins, wird sie aufgefordert,
  sich zu verbinden; das geht auch vorab unter Plugins › Integration › „Install“ (Installieren). Lass deshalb bei jeder
  Aktion die Standardwahl und wähl nicht „No, all users should use the same, preselected connection“, vor allem nicht
  bei schreibenden Aktionen: Sonst handeln alle mit dem hinterlegten Konto
  ([Verbindungen](https://docs.langdock.com/en/using-langdock/integrations/connections)).
- **Bestätigung je Aktion:** Nach dem Hinzufügen stellst du ein, ob die Aktion vorher bestätigt werden muss
  („requires confirmation“); standardmäßig ja. Die Person sieht die Eingaben und klickt „Confirm“. Lesen ohne
  Bestätigung, Anlegen, Ändern und Löschen mit. Das ist eine Rückfrage, keine Sperre. Werkzeuge von MCP-Servern fragen
  standardmäßig nicht, das schaltest du je Werkzeug ein
  ([Integrationen nutzen](https://docs.langdock.com/en/using-langdock/guides/integrations/using-integrations)).
- **Schreibrecht nur auf kontext-index, kontext-log und Feedback-Log:** Häng nur die Tabellen-Aktionen an, die diese drei
  Tabellen brauchen. In Excel sind das „Get table rows“ zum Lesen, „Add table row“ für eine neue Zeile in Feedback-Log,
  kontext-log und Index und „Update table row“ für eine geänderte Zeile im Index. Excel verlangt für alle Aktionen,
  auch zum Lesen, die Berechtigung `Files.ReadWrite.All`.
- **Wer in der Ablage Bearbeitungsrecht braucht:** Weil jede Person mit ihrem eigenen Konto schreibt, zählen ihre
  Rechte in der Ablage. Am Feedback-Log braucht es jede Person, die Feedback geben soll. An kontext-index, kontext-log
  und den Wissensdateien brauchen es nur die Besitzer.
- **Weitere Systeme:** Mail über Microsoft Outlook Email oder Gmail, CRM über HubSpot, Salesforce, Pipedrive oder
  Microsoft Dynamics 365. Bei Outlook nur „Create draft“, „Update draft“ und lesende Aktionen anhängen
  ([Outlook](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/outlook-email)).
- **Ausprobieren:** im normalen Chat mit `@` und dem Namen der Integration
  ([Integrationen](https://docs.langdock.com/en/admin/manage-integrations/integrations-guide)).

## Governance

Alles im Workspace stellt ein Workspace-Admin ein. Die Bestätigung je Aktion stellt, wer den Agenten bearbeitet (siehe
Integrationen).

- **Rot (nie):** Workspace settings › Integrations › Integration wählen › „Scopes and Action Access“ › „Action view“. Jede
  Aktion aus, die sendet, teilt, einlädt oder veröffentlicht, bei Outlook also „Send email“, „Send reply“, „Send draft“
  und „Forward email“ ([Aktionen sperren](https://docs.langdock.com/en/admin/manage-integrations/manage-action-access)).
- **Gelb (Freigabe):** die Bestätigung je Aktion am Agenten, siehe Integrationen.
- **Löschen:** „Enable delete actions“ aus. Dann bleibt jede Aktion der Klasse „Delete“ für alle aus, auch für Admins und
  später neu dazukommende ([Löschen sperren](https://docs.langdock.com/en/admin/manage-integrations/manage-action-level-scopes)).
- **Neue Aktionen:** „New actions enabled by default“ aus, dann bleibt jede neue Aktion aus, bis du sie geprüft hast.
- **Datenschutz:** Anwendung und die meisten Modelle laufen in der EU. Der Vertrag zur Auftragsverarbeitung ist Teil der
  Nutzungsbedingungen. Laut Anbieter werden Kundendaten nie zum Training genutzt. Modelle mit „Extended data retention“
  speichern Ein- und Ausgaben bis zu 30 Tage beim Modellanbieter ([Sicherheit](https://langdock.com/security),
  [Rechtliches](https://docs.langdock.com/en/admin/compliance-and-governance/legal-compliance)).

## Skills

- **Anlegen:** Seitenleiste „Plugins“ › „Erstellen“ › „Skill“. Im Fenster „Neuer Skill“ wählst du „skill-Anweisungen
  schreiben“ (Name, Beschreibung und Anweisungen in die Felder) oder „skill hochladen“ mit einer `SKILL.md` oder einer
  ZIP mit `SKILL.md`. Einen eigenen Punkt „Skills“ hat die Seitenleiste nicht
  ([Anlegen](https://docs.langdock.com/en/using-langdock/skills/creating-skills)).
- **Bearbeiten:** Seitenleiste „Plugins“ › Skill anklicken › „Skill bearbeiten“. Dort änderst du auch den Status im
  Kopf des Skills.
- **Anhängen:** im Editor des Agenten Abschnitt „Skills“ › „Skill hinzufügen“, dann „Update“ (Aktualisieren)
  ([Skills](https://docs.langdock.com/en/using-langdock/skills/introduction)). Ein neuer
  Skill hängt nicht von selbst am Agenten. Lädst du eine neue Fassung hoch, lösch vorher die alte, sonst stehen beide
  unter demselben Namen in der Auswahl.
- **Grenzen:** Name 64, Beschreibung 1.024, Anweisungen 50.000 Zeichen; je Person höchstens 30 aktive Skills. Hängt an
  einem Skill eine Integration, sind deren Aktionen aktiv, sobald der Skill greift, auch sendende
  ([Integrationen](https://docs.langdock.com/en/using-langdock/skills/skills-integrations)).

## Wissensbasis

- **Wissensordner verbinden:** im Editor Abschnitt „Folders“ (Ordner) › „Add folders“ (Ordner hinzufügen), Ordner nach
  Namen suchen oder einen SharePoint-Link einfügen, dann „Attach folder“. Quellen: SharePoint, Google Drive, OneDrive
  oder Confluence Cloud. Dafür brauchst du Bearbeitungsrecht am Agenten. Höchstens 5 Ordner je Agent und 5.000 Dateien
  je Ordner. Geändert wird in der Ablage, nicht in Langdock
  ([Ordner-Abgleich](https://docs.langdock.com/en/using-langdock/guides/integrations/folder-sync)).
- **Abgleich:** einmal am Tag, sofort nur über „Refresh“ am Ordner. Der erste Abgleich kann bis zu einer Stunde dauern.
- **Rechte je Person:** Langdock prüft bei jeder Anfrage mit der Verbindung der fragenden Person, ob sie die Datei lesen
  darf. Was sie im Quellsystem nicht lesen darf, findet der Agent für sie nicht. Der Abgleich läuft über die Verbindung
  der Person, die den Ordner angehängt hat; verlässt sie den Workspace, hört er auf.
- **Ganze Dateien und Tabellen:** Der Ordner liefert Textdateien abschnittsweise. Tabellen im Ordner (XLSX, CSV, Google
  Sheets) liest der Agent ganz. Für ganze Textdateien und für das Schreiben braucht der Agent zusätzlich die Datei- und
  die Tabellen-Integration (siehe Integrationen).
- **Ohne Ablage:** Library › Folders › „Create knowledge base“ und Dateien hochladen. Höchstens 1.000 Dateien, keine
  Tabellen, kein Abgleich ([Knowledge base](https://docs.langdock.com/en/using-langdock/library/knowledge-bases)).

## Testen

- **Technik-Test:** Mach den Technik-Test aus dem [Ablauf](../ablauf-fuer-die-ki.md) (dort Schritt 4) mit einer
  Test-.md in einem echten Agenten-Chat, danach die Testfälle.
- **Evals:** Agent › Tab „Evals“ (Tests) › „New test set“, Fälle einzeln oder als CSV. Standard ist „Dry run“: Aktionen
  werden nur aufgezeichnet, nicht ausgeführt. Es gehen nur einzelne Nachrichten, keine Gespräche. Schreiben und Gespräche
  prüfst du also im echten Chat ([Evals](https://docs.langdock.com/en/using-langdock/agents/agent-evals)).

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
  gelten soll, am Agenten selbst an ([Workspace](https://docs.langdock.com/en/admin/workspace/workspace),
  [Persönlich](https://docs.langdock.com/en/using-langdock/account/custom-instructions)).
- **Datei auf SharePoint oder OneDrive an derselben Stelle ersetzen:** SharePoint hat „Upload file“, aber keine Aktion
  zum Ersetzen. Für OneDrive nennt die Doku ebenfalls keine. Das klärt der Technik-Test; schlägt er fehl, gibt der Skill die neue Fassung aus und der Besitzer ersetzt die
  Datei. Mit Google Drive geht es über „Replace file“.
- **OneDrive schreibt nur ins persönliche OneDrive.** „Upload file“ der OneDrive-Integration erreicht keine Team-Ablagen.
  Eine Aktion zum Verschieben nennt die Doku für OneDrive nicht. Liegt der Wissensordner auf SharePoint, nimm die SharePoint-Integration
  ([OneDrive](https://docs.langdock.com/en/admin/manage-integrations/microsoft-integration-scopes/onedrive)).
- **Eine Integration auf einzelne Dateien begrenzen:** Eine Einstellung dafür nennt die Doku nicht. Setz die Rechte in
  der Ablage und häng nur die nötigen Aktionen an (siehe Integrationen).
- **ZIP im normalen Chat:** Die Doku nennt ZIP-Uploads nur für Agenten. Lade die Dateien einzeln hoch
  ([Dateitypen](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/supported-file-types)).

## Klickwege nachfragen

Fehlt hier ein Klickweg oder wirkt er veraltet, fragt die KI den eingebauten Skill „Platform Help“. Er beantwortet Fragen
zur Nutzung von Langdock und ist in normalen Chats ohne Installation aktiv. In einem Agenten-Chat wirkt er nur, wenn du
ihn anhängst ([System Skills](https://docs.langdock.com/en/using-langdock/skills/system-skills)).

## Noch offen

Das sagt die Doku nicht. Triffst du auf einen dieser Punkte, probier ihn aus oder frag „Platform Help“. Rate nicht.

- Wo der Admin Skills für den Workspace einschaltet.
- Die genauen Namen der Aktionen von Google Sheets.
- Ob „Upload file“ auf SharePoint eine bestehende Datei mit gleichem Namen überschreibt.
- Ob sich eine Integration auf einzelne Dateien oder Tabellen begrenzen lässt.
- Ob ein normaler Chat eine ZIP annimmt und liest.
