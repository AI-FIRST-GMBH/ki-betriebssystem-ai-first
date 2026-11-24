# Microsoft 365 Copilot

Stand: 17.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link. In der Doku heißt das Produkt inzwischen oft nur
„Microsoft Copilot“.

**Kurz:** Gut ist, dass Copilot Mail, Kalender, Teams und SharePoint der Person schon kennt und dabei ihre Rechte und
Vertraulichkeits-Labels beachtet; Skills im Format `SKILL.md` lassen sich seit November 2026 direkt in einen Agenten laden.
Schwierig ist, dass die Anweisungen des Agenten höchstens 8.000 Zeichen lang sein dürfen und nicht in Wissensdateien
ausweichen können. Dazu kann ein Agent aus dem Agent Builder nichts schreiben oder senden: Feedback-Log und
Automatisierungen brauchen Copilot Studio oder Power Automate, und die laufen mit den Rechten dessen, der sie gebaut hat.

**Lizenz:** Für das volle System braucht jede Person eine Copilot-Lizenz. Microsoft verkauft sie als Zusatz zu einem
passenden Grundplan (z. B. Microsoft 365 E3, E5, Business Standard oder Business Premium), als „Copilot Business“ für Firmen
bis 300 Personen oder im Paket Microsoft 365 E7
([Lizenzoptionen](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-licensing)). Ohne Lizenz
gibt es nur Copilot Chat: Agenten dort kennen Anweisungen und das Web, aber kein SharePoint, keine hochgeladenen Dateien,
keine Mails und keine Teams-Chats. SharePoint und hochgeladene Dateien gehen alternativ über nutzungsbasierte Abrechnung
(Copilot Credits), Mails, Teams-Chats und Personen-Daten nur mit Lizenz
([Lizenz und Agenten](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/prerequisites#agent-capabilities-and-licensing-models)).

## Agent

- **Anlegen:** ein geteilter Agent aus dem Agent Builder: Copilot › **Agents & Skills** › **New agent** › **Skip to
  configure**. Die [Anweisungen des Agenten](../1-agent/anweisungen-des-agenten.md) kommen ins Feld **Instructions**,
  höchstens 8.000 Zeichen. Danach **Create** › **Share** mit dem Team (Rolle **Can chat**; Besitzer bekommen **Can edit**)
  ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents),
  [Agent teilen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-share-manage-agents)).
- **Anweisungen nie in Wissensdateien auslagern:** Microsoft behandelt Wissen nicht als Anweisung. Ein Schutzfilter kann
  anweisungsartige Sätze darin blockieren, kürzen oder bereinigen, und jeder mit Schreibrecht an der Datei könnte den
  Agenten umsteuern ([Anweisungen schreiben](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-instructions)).
- **Profil und Governance:** Das [Profil](../1-agent/abteilungsprofil.md) und das
  [Governance-Handbuch](../4-governance/governance-handbuch.md) hängst du als Wissen an den Agenten (**Configure** ›
  **Knowledge**). Markdown steht nicht in der Liste der Datei-Typen für hochgeladene Dateien, deshalb als `.docx`
  speichern. Hochgeladene Dateien sieht jeder, der den Agenten nutzen darf (siehe Governance). Grenzen und Ampel gehören
  zusätzlich kurz in die Anweisungen, weil der Schutzfilter sie in einer Wissensdatei kürzen könnte.
- **Wo der Agent wirkt:** nur im Gespräch mit dem Agenten (Agenten-Liste oder @-Erwähnung); ein Kennzeichen im
  Eingabefeld zeigt, ob der Agent oder der normale Copilot antwortet
  ([Aufrufwege](https://learn.microsoft.com/en-us/agents/design-guidelines/agent-entry-points)).
  [OFFEN: ob Copilot im Seitenbereich von Word, Outlook und Excel einen eigenen Agenten aufrufen kann]
- **Bearbeiten:** Copilot › **All agents** › beim Agenten **...** › **Edit** › Reiter **Configure**, dort **Knowledge**,
  **Skills** und die Schalter für Fähigkeiten
  ([Agent teilen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-share-manage-agents)).
- **Agent Builder oder Copilot Studio:** Ein Agent aus dem Agent Builder hat **keine Aktionen**: kein Schreiben, kein
  Senden, nichts außerhalb seines Wissens. Wer schreiben will (Feedback-Log, Automatisierungen), braucht Copilot Studio
  oder Power Automate ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents)).
- **Persönliche Anweisung:** Copilot Chat › **Settings and more** › **Chat settings** › **Personalization** › Kachel
  **Custom instructions** › **Edit instructions** › **Save instructions**. Personalisierung und Gedächtnis sind laut Doku
  Vorschau. Schaltet der Admin oder die Person die Anweisung aus, bleibt der Text gespeichert, wird aber nicht mehr
  angewendet ([Eigene Anweisung](https://support.microsoft.com/en-us/microsoft-365-copilot/customize-how-microsoft-365-copilot-responds-to-you),
  [Personalisierung verwalten](https://learn.microsoft.com/en-us/copilot/microsoft-365/copilot-personalization-memory)).
  [OFFEN: Zeichengrenze] [OFFEN: ob die persönliche Anweisung im geteilten Agenten wirkt]

## Skills

- **Anlegen im Agent Builder:** Skill-Ordner aus der [Skill-Vorlage](../2-skills/skill-vorlage.md) als `.zip` packen,
  dann Agent › **Configure** › **Skills** › **Add** › `.zip` hochladen. Nie als Wissensdatei
  ([Skills in Agenten](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-skills),
  [Skill hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-skills)).
- **Grenzen im Agent Builder:** höchstens 8 Skills je Agent, `.zip` bis 50 MB, Anleitung unter 20.000 Zeichen, nur
  `SKILL.md` allein geht nicht. Ein Skill gilt nur in seinem Agenten. Mit Information Barriers (Purview) können nur Admins
  Skills einbauen.
- **Copilot Studio:** Agent › Reiter **Build** › **Skills** › **Add skill** › **Upload a skill**. Welche Skill-Arten
  gehen, hängt von der Laufumgebung (harness) des Agenten ab
  ([Skills in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview)).
- **Feedback-Log:** eine Tabelle für den [Feedback-Skill](../2-skills/feedback-skill.md) (Kopfzeile in
  [feedback-log.csv](../2-skills/feedback-log.csv)), z. B. Excel auf SharePoint oder eine SharePoint-Liste. Ein Agent aus
  dem Agent Builder kann nicht hineinschreiben. Schreiben geht über die Aktion **Create item** des SharePoint-Connectors in
  einem Copilot-Studio-Agenten oder Flow; **Delete item** verbietest du über die Aktionssperre (siehe Governance). Der
  Eintrag läuft mit der Anmeldung der Verbindung (siehe Automatisierungen). Lesen kann ein Agent die Liste als Wissen
  (**Knowledge** › **Browse** › **Recent lists**), höchstens eine Liste je Agent, bis 20.000 Zeilen
  ([SharePoint-Connector](https://learn.microsoft.com/en-us/connectors/sharepointonline/),
  [Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
  [OFFEN: ob und wie der Ersteller je Eintrag mitgeschrieben wird] Auswertung und Mitschrift mit IT und Betriebsrat klären.
- **Testen:** im Agenten im Reiter **Try it**, mit **New chat** neu beginnen. **Try it** folgt denselben Anweisungen wie
  der fertige Agent, kann aber nicht alles (z. B. keine anderen Agenten per @ erwähnen)
  ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents)).
  [OFFEN: ob „Try it“ Gedächtnis und persönliche Anweisung nutzt]
- **Zweiter Agent zum Prüfen:** ein eigener geteilter Agent mit der Prüf-Anleitung als Anweisung, im Arbeits-Chat per
  @-Erwähnung dazuholen; per @ lassen sich mehrere Agenten in einem Gespräch nutzen. In Copilot Studio als verbundener
  Agent: Haupt-Agent › Seite **Agents** › **Add an agent**. Verbundene Agenten sind dort teils Vorschau; mehr Agenten
  heißt mehr Wartezeit und mehr zu prüfen
  ([Aufrufwege](https://learn.microsoft.com/en-us/agents/design-guidelines/agent-entry-points),
  [Andere Agenten anbinden](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-add-other-agents)).

## Wissensbasis

- **Wissensordner:** eigene SharePoint-Bibliothek, eine Word-Datei je Thema. Markdown steht nicht in der Liste der
  Datei-Typen für hochgeladene Dateien, deshalb die Textdateien aus der
  [Vorlage](../3-wissensbasis/vorlagen/vorlage-kontextdatei.md) als `.docx` speichern. [OFFEN: welche Datei-Typen SharePoint-Wissen genau liest]
- **Verbinden:** im Agenten **Configure** › **Knowledge** › **Browse** (Attach cloud files) › Bibliothek oder Ordner
  wählen. Höchstens 100 SharePoint-Dateien je Agent. Neue Dateien sind erst nach einigen Minuten nutzbar („Preparing“)
  ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
- **Rechte:** Wer den Agenten nutzt, sieht nur Dateien, für die er selbst Leserechte hat. Hochgeladene Dateien (höchstens
  20) sieht dagegen jeder, der den Agenten nutzen darf. Schreibrecht nur für Besitzer: Bibliothek › Zahnrad › **Library
  settings** › **Permissions for this document library** › **Stop Inheriting Permissions**
  ([Berechtigungen](https://support.microsoft.com/en-us/office/customize-permissions-for-a-sharepoint-list-or-library-02d770f3-59eb-4910-a608-5f84cc297782)).
- **Versionen:** Der Versionsverlauf ist in neuen Bibliotheken an (Bibliothek › **Library settings** › **Versioning
  settings**) ([Versionsverlauf](https://support.microsoft.com/en-us/office/enable-and-configure-versioning-for-a-list-or-library-1555d642-23ee-446a-990a-bcab618c7a37)).
- **kontext-index:** den Index mit den genauen Dateinamen in die Anweisungen des Agenten (Feld **Instructions**); er zählt
  zu den 8.000 Zeichen. Microsoft rät, Wissensquellen in der Anweisung beim Namen zu nennen
  ([Anweisungen schreiben](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-instructions)).
- **Tabellen:** Eine SharePoint-Liste liest der Agent als Wissen, höchstens eine Liste je Agent (siehe Feedback-Log bei
  Skills). Schreiben, etwa in den kontext-log, geht nur mit Copilot Studio oder Power Automate.

## Governance

Das stellt die IT ein, nicht die einzelne Person: im Microsoft 365 Admin Center und, sobald Copilot Studio oder Power
Automate im Spiel sind, im Power Platform Admin Center. Die Ampel aus dem
[Governance-Handbuch](../4-governance/governance-handbuch.md) steht kurz in den Anweisungen des Agenten; das Handbuch liegt
für Menschen zusätzlich in der Bibliothek.

- **Rot (nie) in Copilot Studio und Power Automate:** Power Platform Admin Center › **Security** › **Data and privacy** ›
  **Data policy** › Richtlinie › **Edit policy** › Connector › **Configure connectors** › **Connector actions**. Dort je
  Connector die Aktionen einzeln sperren, z. B. Mail senden, Element oder Datei löschen, Teilen. Für Aktionen, die der
  Anbieter später ergänzt, die Standard-Einstellung auf „Block“ setzen. Das darf nur ein System Administrator der Power
  Platform. Die Sperre gilt nicht für eigene Connectoren. Auslöser lassen sich bisher nur per PowerShell sperren
  ([Aktionen sperren](https://learn.microsoft.com/en-us/power-platform/admin/connector-action-control)). Auch Auslöser für
  selbst laufende Agenten kann die IT in der Data Policy verbieten
  ([Auslöser](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about)).
- **Agent Builder:** Diese Agenten haben **keine Aktionen**, also nichts zu sperren
  ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents)).
  [OFFEN: ob Copilot selbst, ohne Agent, Mails senden oder Dateien teilen kann und wo die IT das abschaltet]
- **Wer Agenten nutzt und teilt:** Microsoft 365 Admin Center › **Agents** › **Settings**: **User access** (wer Agenten
  nutzen darf), **Sharing** (wer mit der ganzen Firma teilen darf; Teilen mit einzelnen Personen bleibt immer möglich),
  **Agent and plugin access** (nur Agenten von Microsoft und aus der eigenen Firma)
  ([Agenten-Einstellungen](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-settings)). Agenten bauen
  lässt sich nicht getrennt abschalten, solange Agenten an sind
  ([Agent teilen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-share-manage-agents)).
- **Hochgeladene Dateien:** Jeder, der einen Agenten nutzen darf, bekommt Antworten aus dessen hochgeladenen Dateien.
  Vertrauliches deshalb nur in SharePoint mit Rechten, nie hochladen
  ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
- **Gedächtnis:** Es ist standardmäßig an. Die Teamregel (an oder aus) setzt der Tenant-Admin über den Schalter „Enhanced
  personalization“ (per Microsoft Graph); ist er aus, kann die Person Gedächtnis und persönliche Anweisung nicht
  einschalten. Sonst schaltet jede Person selbst unter **Settings** › **Personalization**. Der Admin kann nicht festlegen,
  was ins Gedächtnis kommt, und Aufbewahrungs-Richtlinien aus Purview gelten dafür nicht
  ([Personalisierung verwalten](https://learn.microsoft.com/en-us/copilot/microsoft-365/copilot-personalization-memory)).
  Zum Testen Gedächtnis aus.
- **Websuche:** Abschalten über die Richtlinie „Allow web search in Copilot“ im Cloud Policy Service für Microsoft 365
  ([Websuche](https://learn.microsoft.com/en-us/copilot/microsoft-365/manage-public-web-access)).
- **Datenschutz:** Copilot hält laut Microsoft die DSGVO und die EU-Datengrenze (EU Data Boundary) ein. Prompts, Antworten
  und Daten aus Microsoft 365 trainieren keine Grundmodelle. Ausnahme: Modelle von Anthropic sind derzeit von der
  EU-Datengrenze ausgenommen; ob sie genutzt werden, entscheidet der Admin
  ([Datenschutz Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)). Bei der
  Websuche schickt Copilot eine kurze Suchanfrage an Bing. Dafür gelten weder der Vertrag zur Auftragsverarbeitung (DPA)
  noch die EU-Datengrenze; Microsoft ist dafür selbst Verantwortlicher
  ([Websuche](https://learn.microsoft.com/en-us/copilot/microsoft-365/manage-public-web-access)). Hochgeladene Dateien
  eines Agenten liegen in der Standard-Region des Tenants
  ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
  Keine Rechtsberatung: Klärt Vertrag, Datenort und Modelle mit Datenschutz und IT.

## Automatisierungen

- **Wege:** Copilot Studio: Agent mit Auslöser (z. B. „Recurrence“ für einen Zeitplan oder „When an item is created in
  SharePoint“). Oder ein Power-Automate-Flow. Für einfache Berichte reicht ein geplanter Prompt: unter einer Nachricht in
  Copilot Chat **Schedule this** ([Auslöser](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about),
  [Geplante Prompts](https://support.microsoft.com/en-us/topic/schedule-your-most-used-copilot-prompts-29dfd5fb-211a-4515-88a6-730b8074e489)).
  Den Auftrag beschreibst du wie in [Automatisierungen](../5-automatisierungen/README.md).
- **Mit wessen Rechten:** Auslöser in Copilot Studio nutzen nur die Anmeldung des Erstellers; wer den Agenten nutzt, kommt
  so an dessen Daten. Ein geteilter Flow nutzt die eingebauten Verbindungen seines Erstellers, außer eine Verbindung ist
  auf „Provided by run-only user“ gestellt ([Flow teilen](https://learn.microsoft.com/en-us/power-automate/create-team-flows)).
- **Kosten:** Jeder Auslöser verbraucht Copilot Credits. Ein kurzer Takt kostet viele Credits.
- **Geplante Prompts:** brauchen eine Lizenz und gehen zunächst nicht in Teams, Outlook und mobil.
  [OFFEN: ob ein geplanter Prompt einen eigenen Agenten aufrufen kann]
  [OFFEN: ob ein geplanter Prompt Skills und Wissen des Agenten nutzt]
- **Klein anfangen:** Eine wiederkehrende Prüfung erst von Hand im Agenten laufen lassen, später als Copilot-Studio-Agent
  mit Auslöser „Recurrence“ oder als geplanten Prompt.

## Setup mit dem Start-Prompt

Lade das ZIP dieses Repositorys in einem **normalen Chat** hoch (nicht im Agenten) und füg den
[Start-Prompt](../START-PROMPT.md) ein. [OFFEN: ob der Chat ZIP-Dateien annimmt; sonst entpacken und die Dateien einzeln
hochladen] Die KI führt dich durch Agent, erste Skills und Wissen; alles Weitere kommt in den Agenten oder die
SharePoint-Bibliothek.
