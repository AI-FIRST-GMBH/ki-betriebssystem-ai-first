# Microsoft 365 Copilot

**Hilfe mit Datum:** Diese Seite sagt, was wir über Copilot wissen. Fest ist das Konzept, nicht der Klickweg. Sieht es
bei dir anders aus, gilt die Plattform: Schlag in der Doku nach, die Links stehen an jeder Angabe.

Stand: 24.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link. In der Doku heißt das Produkt inzwischen oft nur
„Microsoft Copilot“.

**Noch nicht durchgespielt:** Diese Seite ist aus der Doku zusammengestellt. Einen echten Durchlauf wie für Langdock
gab es noch nicht. Bekannte Lücken:

- Der Ablauf sagt nicht, wann du zwischen Agent Builder und Copilot Studio wählst. Klär das vor Abschnitt 1.1.
- Wie der kontext-index in die 8.000 Zeichen der Anweisung passt, ist nicht geklärt.
- Die Vorlagen liefern Name, Beschreibung und Anweisungen eines Skills, aber keine fertige `SKILL.md` zum Zippen.
- Für die Laufumgebung „Standard“ in Copilot Studio fehlen die meisten Klickwege.
- Die Anweisungen des Agenten sprechen vom „Tabellen-Werkzeug“ und von Integrationen. In Copilot heißen diese Dinge
  anders oder fehlen.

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

Wie du startest, steht in [Schritt 0](../0-START-HIER.md). Die Reihenfolge gibt der [Ablauf](../ablauf-fuer-die-ki.md)
vor. Diese Seite sagt je Baustein, wo du in Copilot klickst und was dort gilt.

## Zwei Wege: Agent Builder oder Copilot Studio

Der **Agent Builder** steckt in Microsoft 365 Copilot und ist einfach, aber ohne Aktionen. **Copilot Studio** ist ein
eigenes Werkzeug mit Aktionen über Connectoren der Power Platform. In Copilot Studio läuft jeder Agent in einer
Laufumgebung (harness): „Microsoft Copilot“ (neu, mit Skills) oder „Standard“ (älter, ohne Skills)
([Laufumgebungen](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview),
[Vergleich](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview)).

| Baustein | Agent Builder | Copilot Studio |
| --- | --- | --- |
| Geteilter Agent mit Anweisung, Profil, Governance | ja | ja |
| Grenze der Anweisung | 8.000 Zeichen | 8.000 Zeichen (Standard) |
| Skills im Format `SKILL.md` | ja, bis 8 je Agent | nur in der Laufumgebung Microsoft Copilot |
| Wissensordner aus SharePoint oder OneDrive | ja | ja |
| Tabellen und Dateien schreiben | nein | ja, über Connector-Aktionen |
| Bestätigung vor jeder Aktion | entfällt, keine Aktionen | Standard: je Werkzeug |

Nimm den Agent Builder, wenn das Team ohne Schreiben auskommt: Dann trägt der Besitzer alles selbst ein (siehe „Was
hier nicht geht“). Nimm Copilot Studio, wenn der Agent Feedback-Log, kontext-log und kontext-index selbst pflegen soll.

## Vorher klären (Admin)

- **Agent Builder:** Die IT muss dir Agenten erlauben (siehe Governance). Für SharePoint-Wissen, Mails und Teams
  brauchst du eine Copilot-Lizenz. Skills gehen schon mit Copilot Chat ohne Zusatzlizenz
  ([Skill hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-skills)).
  Ist Restricted SharePoint Search an, geht SharePoint nicht als Wissen
  ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
- **Copilot Studio:** Du brauchst eine Power-Platform-Umgebung, in der du Agenten bauen darfst. Umgebungen vom Typ
  „Dataverse for Teams“ gehen für die Laufumgebung Microsoft Copilot nicht. Eine eigene Copilot-Studio-Lizenz brauchst
  du dafür nicht, aber Bauen, Testen und Nutzen verbraucht Copilot Credits. Welche Connectoren erlaubt sind, legt die IT
  in der Data Policy fest (siehe Governance). Damit das Team den Agenten in Teams installieren kann, muss die
  Organisation Power-Platform-Apps in Teams zulassen
  ([Teams und Copilot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams)).

## Agent

- **Anlegen im Agent Builder:** Copilot › **Agents & Skills** › **New agent** › **Skip to configure**. Dann **Name**
  (höchstens 30 Zeichen), **Description** (höchstens 1.000) und **Instructions** (höchstens 8.000). Die
  [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md) liegen genau an dieser Grenze. Passen sie ausgefüllt
  nicht, kürze sie (siehe „Kürzen auf 8.000 Zeichen“). Danach **Create** › **Share** mit dem Team: Rolle **Can chat**, Besitzer bekommen **Can edit**
  ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents),
  [Agent teilen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-share-manage-agents)).
- **Anlegen in Copilot Studio, Laufumgebung Microsoft Copilot:** auf
  [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com/) auf der Startseite die Karte für einen neuen
  Agenten wählen, dann Reiter **Build** › Bereich **Instructions** › Text einfügen › **Save**
  ([Starten](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-first-bot),
  [Anweisung](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-instructions)).
- **Anlegen in Copilot Studio, Laufumgebung Standard:** Startseite › **Other ways to build**. Im Agenten **Overview** ›
  Bereich **Instruction** › **Edit** › **Save**, höchstens 8.000 Zeichen
  ([Agent anlegen](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-first-bot)).
- **Vom Agent Builder nach Copilot Studio:** im Agenten **...** › **Copy to Copilot Studio**. Mit kommen Name,
  Beschreibung, Anweisung sowie SharePoint-Dateien, -Ordner und Webseiten als Wissen. Hochgeladene Dateien lädst du neu
  hoch; Skills stehen nicht in der Liste dessen, was mitkommt. Das Kopieren braucht eine Copilot-Studio- oder
  Copilot-Lizenz und das Recht „Dataverse“ in der Microsoft-365-Lizenz
  ([Kopieren](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/copy-agent-to-copilot-studio)).
- **Profil und Governance-Handbuch:** Das [Profil](../1-agent/vorlage-profil.md) und das
  [Governance-Handbuch](../4-governance/vorlage-governance-handbuch.md) hängst du als Wissen an. Agent Builder:
  **Configure** › **Knowledge** › **Upload**, höchstens 20 hochgeladene Dateien. Markdown (`.md`) steht nicht in der
  Liste der Datei-Typen, `.docx` und `.txt` schon: Speichere beide Dateien deshalb als `.docx` oder `.txt`
  ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
  Copilot Studio (Microsoft Copilot): Reiter **Build** › **Knowledge** › im Dialog **Add knowledge** die Datei ins
  Upload-Feld ziehen; die Laufumgebung bringt einen eingebauten Skill für Markdown-Dateien mit
  ([Wissen in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/knowledge-add-existing-copilot),
  [Skills in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview)).
- **Anweisungen nie in Wissensdateien auslagern:** Microsoft behandelt Wissen nicht als Anweisung. Ein Schutzfilter kann
  anweisungsartige Sätze darin blockieren, kürzen oder bereinigen, und jeder mit Schreibrecht an der Datei könnte den
  Agenten umsteuern. Grenzen und Ampel gehören deshalb zusätzlich kurz in die Anweisung
  ([Anweisungen schreiben](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-instructions)).
- **Wo der Agent wirkt:** nur im Gespräch mit dem Agenten (Agenten-Liste oder @-Erwähnung); ein Kennzeichen im
  Eingabefeld zeigt, ob der Agent oder der normale Copilot antwortet
  ([Aufrufwege](https://learn.microsoft.com/en-us/agents/design-guidelines/agent-entry-points)).
- **Bearbeiten:** Copilot › **All agents** › beim Agenten **...** › **Edit** › Reiter **Configure**, dort **Knowledge**,
  **Skills** und die Schalter für Fähigkeiten.
- **Persönliche Anweisung:** Copilot Chat › **Settings and more** › **Chat settings** › **Personalization** › Kachel
  **Custom instructions** › **Edit instructions** › **Save instructions**. Personalisierung und Gedächtnis sind laut Doku
  Vorschau. Schaltet der Admin oder die Person die Anweisung aus, bleibt der Text gespeichert, wird aber nicht mehr
  angewendet ([Eigene Anweisung](https://support.microsoft.com/en-us/microsoft-365-copilot/customize-how-microsoft-365-copilot-responds-to-you)).

## Kürzen auf 8.000 Zeichen

Die [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md) haben leer 8.000 Zeichen, genau so viele, wie das Feld
nimmt. Mit deinen Angaben können sie länger werden. Passen sie nicht, kürze in dieser Reihenfolge:

1. Streich den Abschnitt „## Dateien und konkurrierende Skills“ ganz (893 Zeichen). Er betrifft eingebaute Datei-Skills
   und persönliche Skills. Danach hat die leere Vorlage rund 7.100 Zeichen.
2. Reicht das nicht und kann der Agent nicht schreiben (Agent Builder): Streich die Stellen zum Feedback-Skill (den
   Abschnitt „## Feedback“ und die Ausnahme zum Feedback-Log unter „## Datenquellen und Integrationen“). Setz dafür einen
   Satz ein, der das Feedback als Vorschlag zum Kopieren ausgeben lässt, etwa: „Feedback mit Dauerwirkung gibst du als
   fertige Zeile für das Feedback-Log aus; der Besitzer trägt sie ein. Behaupte nie, dass etwas künftig gilt.“
3. Nie streichen: die Regeln aus „## Wichtige Regeln“ und die Ampel (in der Vorlage Punkt 4 unter „## Ausführung“).

Steht der kontext-index zusätzlich in der Anweisung (siehe Wissensbasis), zählt er zu den 8.000 Zeichen. Sag nach dem
Kürzen, was weggefallen ist.

## Integrationen

- **Tabellen lesen** (kontext-index, kontext-log, Feedback-Log): Im Agent Builder als Wissen. Excel-Dateien gehen
  (`.xlsx` bis 30 MB beim Hochladen), Microsoft rät aber, die Daten in **einem** Blatt zu halten. Eine SharePoint-Liste
  geht genau einmal je Agent, bis 20.000 Zeilen: **Knowledge** › **Browse** › **Recent lists** oder der direkte Link der
  Liste, keine gefilterte Ansicht
  ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
  In Copilot Studio liest die Aktion **List rows present in a table** des Connectors Excel Online (Business) eine
  Excel-Tabelle, standardmäßig nur bis 256 Zeilen, mehr mit eingeschalteter Paginierung
  ([Excel-Connector](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/)).
- **Tabellen schreiben (nur Copilot Studio):** **Build** › **Tools** › **Add a tool** › Reiter **Connectors** ›
  Connector wählen › **Add**. Wähl nur die Aktionen aus, die die Skills brauchen
  ([Werkzeug hinzufügen](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/add-tools-custom-agent)).
  Excel Online (Business): **Add a row into a table** für kontext-log und Feedback-Log, **Update a row** für eine Zeile
  im kontext-index (findet die Zeile über eine Schlüsselspalte und ändert nur den ersten Treffer). Die Daten müssen in
  der Datei als Tabelle angelegt sein, und niemand soll gleichzeitig von Hand in dieselbe Datei schreiben. Für eine
  SharePoint-Liste: **Create item** und **Update item**
  ([SharePoint-Connector](https://learn.microsoft.com/en-us/connectors/sharepointonline/)). **Delete a row** und
  **Delete item** wählst du nicht aus. Damit der Agent nur in diese Tabellen schreibt, legst du im Werkzeug unter
  **Inputs** Datei und Tabelle fest
  ([Werkzeuge verwalten](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/tools-manage)).
- **Dateien lesen und schreiben (nur Copilot Studio):** SharePoint-Connector mit **Get file content** (ganze Datei),
  **Create file**, **Update file**, **Move file** (ins Archiv) und **List folder**.
- **Mit wessen Konto:** Der Agent Builder liest immer mit den Rechten der fragenden Person. Mails kommen nur aus dem
  eigenen Postfach; wer deinen geteilten Agenten nutzt, bekommt deine Mails nicht. Copilot Studio, Standard: je Werkzeug
  **Authentication** auf **End user** (Standard, jede Person mit ihrem Konto) oder **Maker-provided** (dein Konto für
  alle). Für Schreibwerkzeuge **End user** lassen, dann gelten die SharePoint-Rechte der Person
  ([Werkzeuge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent)). Copilot Studio,
  Microsoft Copilot: Meldet sich ein Werkzeug mit dem Konto jeder Person an, richtet sie ihre Verbindung beim ersten
  Aufruf selbst ein. Auslöser laufen immer mit dem Konto des Erstellers (siehe Automatisierungen).
- **Freigabe vor Aktionen:** Copilot Studio, Standard: Werkzeug › **Details** › **Ask the end user before running** auf
  **Yes** stellen; die Voreinstellung ist **No**. Die Freigabe-Stopps der Ampel in der Anweisung gelten zusätzlich, sind
  aber nur eine Anweisung, keine Sperre.
- **Outlook, Teams, CRM:** Im Agent Builder als Wissen: **Knowledge** › Suchfeld › **My emails** (das ganze eigene
  Postfach), Teams mit bis zu 5 Chats und 5 Besprechungen oder **My Teams chats and meetings**, ein CRM über
  Copilot-Connectoren, die der Admin einschaltet. Dynamics 365 und Power Apps gehen über „Business Applications in
  Work IQ“ und nur lesend. In Copilot Studio gibt es dafür Connectoren, etwa Office 365 Outlook zum Senden von Mails.
  Senden ist laut Ampel nie ohne Freigabe; sperr es nach Governance.

## Governance

Das stellt die IT ein, nicht die einzelne Person: im Microsoft 365 Admin Center und, sobald Copilot Studio oder Power
Automate im Spiel sind, im Power Platform Admin Center. Die Ampel aus dem
[Governance-Handbuch](../4-governance/vorlage-governance-handbuch.md) steht kurz in den Anweisungen des Agenten; das Handbuch liegt
für Menschen zusätzlich in der Bibliothek.

- **Rot (nie) in Copilot Studio und Power Automate:** Power Platform Admin Center › **Security** › **Data and privacy** ›
  **Data policy** › Richtlinie › **Edit policy** › Connector › **Configure connectors** › **Connector actions**. Dort je
  Connector die Aktionen einzeln sperren, z. B. Mail senden, Element oder Datei löschen, Teilen. Für Aktionen, die der
  Anbieter später ergänzt, die Standard-Einstellung auf „Block“ setzen. Das darf nur ein System Administrator der Power
  Platform. Die Sperre gilt nicht für eigene Connectoren. Auslöser lassen sich bisher nur per PowerShell sperren
  ([Aktionen sperren](https://learn.microsoft.com/en-us/power-platform/admin/connector-action-control)). Auch Auslöser für
  selbst laufende Agenten kann die IT in der Data Policy verbieten
  ([Auslöser](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about)).
- **Agent Builder:** Diese Agenten haben keine Aktionen, also nichts zu sperren.
- **Wer Agenten nutzt und teilt:** Microsoft 365 Admin Center › **Agents** › **Settings**: **User access** (wer Agenten
  nutzen darf), **Sharing** (wer mit der ganzen Firma teilen darf; Teilen mit einzelnen Personen bleibt immer möglich),
  **Agent and plugin access** (nur Agenten von Microsoft und aus der eigenen Firma)
  ([Agenten-Einstellungen](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-settings)). Agenten bauen
  lässt sich nicht getrennt abschalten, solange Agenten an sind.
- **Hochgeladene Dateien:** Jeder, der einen Agenten nutzen darf, bekommt Antworten aus dessen hochgeladenen Dateien.
  Vertrauliches deshalb nur in SharePoint mit Rechten, nie hochladen.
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
  noch die EU-Datengrenze; Microsoft ist dafür selbst Verantwortlicher. Hochgeladene Dateien eines Agenten liegen in der
  Standard-Region des Tenants. Keine Rechtsberatung: Klärt Vertrag, Datenort und Modelle mit Datenschutz und IT.

## Skills

- **Agent Builder:** Skill-Ordner aus der [Skill-Vorlage](../2-skills/vorlage-skill.md) als `.zip` packen (`SKILL.md`
  mit `name` und `description` im YAML-Kopf, Anleitung unter 20.000 Zeichen), dann **Configure** › **Skills** › **Add** ›
  `.zip` hochladen › Name, Beschreibung und Dateien prüfen. Nie als Wissensdatei
  ([Skill hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-skills),
  [Skills in Agenten](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-skills)).
  Grenzen: höchstens 8 Skills je Agent, `.zip` bis 50 MB, nur `SKILL.md` allein geht nicht. Ein Skill gilt nur in
  seinem Agenten. Mit Information Barriers (Purview) können nur Admins Skills einbauen.
- **Copilot Studio, Microsoft Copilot:** **Build** › **Skills** › **Add skill** › **Upload a skill**. Es geht eine
  `.md`-Datei mit YAML-Kopf oder eine `.zip` mit `SKILL.md`
  ([Skill hochladen](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing)).
- **Copilot Studio, Standard:** kennt keine Skills. Dann legst du jeden Skill als eigene Wissensdatei an und nennst sie
  in der Anweisung beim Namen.
- **Danach:** den Skill im kontext-index eintragen (Tab Aufgaben).
- **Feedback-Log:** eine Tabelle für den [Feedback-Skill](../5-lernschleife/skill-feedback.md) (Kopfzeile in
  [vorlage-feedback-log.csv](../5-lernschleife/vorlage-feedback-log.csv)), z. B. Excel auf SharePoint oder eine SharePoint-Liste.
  Lesen und Schreiben: siehe Integrationen.

## Wissensbasis

- **Wissensordner:** eine eigene SharePoint-Bibliothek, eine Word-Datei je Thema. Die Textdateien aus der
  [Vorlage](../3-wissensbasis/vorlage-kontextdatei.md) speicherst du als `.docx` (Markdown: siehe Agent).
- **Verbinden:** Agent Builder: **Configure** › **Knowledge** › **Browse** (Attach cloud files) oder **Enter URL** mit
  einem SharePoint-Link, der den Sitepfad enthält und keine Parameter hat. Höchstens 100 SharePoint-Dateien und 50
  OneDrive-Dateien je Agent. Neue Dateien sind erst nach einigen Minuten nutzbar („Preparing“)
  ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
  Copilot Studio: **Build** › **Knowledge** › **SharePoint** oder **OneDrive for Business**. Bei OneDrive höchstens 5
  Einträge je Auswahl, ein Ordner zählt als ein Eintrag
  ([Wissen in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/knowledge-add-existing-copilot)).
- **Rechte:** Wer den Agenten nutzt, sieht aus SharePoint nur Dateien, für die er selbst Leserechte hat. Schreibrecht
  nur für Besitzer: Bibliothek › Zahnrad › **Library settings** › **Permissions for this document library** › **Stop
  Inheriting Permissions**
  ([Berechtigungen](https://support.microsoft.com/en-us/office/customize-permissions-for-a-sharepoint-list-or-library-02d770f3-59eb-4910-a608-5f84cc297782)).
- **Versionen:** Der Versionsverlauf ist in neuen Bibliotheken an (Bibliothek › **Library settings** › **Versioning
  settings**) ([Versionsverlauf](https://support.microsoft.com/en-us/office/enable-and-configure-versioning-for-a-list-or-library-1555d642-23ee-446a-990a-bcab618c7a37)).
- **kontext-index:** Er hat fünf Tabs, Microsoft rät aber zu einem Blatt je Arbeitsmappe. Schreib den Index deshalb
  zusätzlich mit den genauen Dateinamen in die Anweisung des Agenten (Feld **Instructions**); er zählt zu den 8.000
  Zeichen. Microsoft rät ohnehin, Wissensquellen in der Anweisung beim Namen zu nennen.

## Testen

- **Agent Builder:** im Agenten der Reiter **Try it**, mit **New chat** neu beginnen. **Try it** folgt denselben
  Anweisungen wie der fertige Agent, kann aber nicht alles (z. B. keine anderen Agenten per @ erwähnen).
- **Copilot Studio (Microsoft Copilot):** Reiter **Preview** zum Ausprobieren, Reiter **Evaluate** für Testsätze.
- **Technik-Test:** Mach danach den Technik-Test aus dem [Ablauf](../ablauf-fuer-die-ki.md) (dort Schritt 4). Im Agent
  Builder gilt bei allen Schreib-Zeilen gleich die Rückfallebene.
- **Copilot-Studio-Agenten freigeben:** **Channels** › Kachel **Microsoft 365 and Microsoft Teams** › **Make agent
  available in Microsoft Copilot** › **Add channel**, dann **Availability options** › **Show to my teammates and shared
  users**.

## Automatisierungen

- **Wege:** Copilot Studio: Agent mit Auslöser (z. B. „Recurrence“ für einen Zeitplan oder „When an item is created in
  SharePoint“). Oder ein Power-Automate-Flow. Für einfache Berichte reicht ein geplanter Prompt: unter einer Nachricht in
  Copilot Chat **Schedule this** ([Auslöser](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about),
  [Geplante Prompts](https://support.microsoft.com/en-us/topic/schedule-your-most-used-copilot-prompts-29dfd5fb-211a-4515-88a6-730b8074e489)).
  Den Auftrag beschreibst du wie in [Automatisierungen](../6-automatisierungen/README.md).
- **Mit wessen Rechten:** Auslöser in Copilot Studio nutzen nur die Anmeldung des Erstellers; wer den Agenten nutzt, kommt
  so an dessen Daten. Ein geteilter Flow nutzt die eingebauten Verbindungen seines Erstellers, außer eine Verbindung ist
  auf „Provided by run-only user“ gestellt ([Flow teilen](https://learn.microsoft.com/en-us/power-automate/create-team-flows)).
- **Kosten:** Jeder Auslöser verbraucht Copilot Credits. Ein kurzer Takt kostet viele Credits.
- **Geplante Prompts:** brauchen eine Lizenz und gehen zunächst nicht in Teams, Outlook und mobil.
- **Klein anfangen:** Eine wiederkehrende Prüfung erst von Hand im Agenten laufen lassen, später als Copilot-Studio-Agent
  mit Auslöser „Recurrence“ oder als geplanten Prompt.

## Was hier nicht geht und was du stattdessen tust

- **Der Agent Builder schreibt nichts:** keine Aktionen, also kein Eintrag in Tabellen, kein Ersetzen von Dateien, kein
  Senden ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents)).
  Stattdessen gibt der Skill aus, was geschrieben werden soll, und der Besitzer trägt es selbst ein:
  - **Feedback-Log:** Der [Feedback-Skill](../5-lernschleife/skill-feedback.md) gibt die fertige Zeile aus. Der Besitzer
    fügt sie in die Tabelle ein.
  - **kontext-einpflegen:** Der Skill [kontext-einpflegen](../3-wissensbasis/skill-kontext-einpflegen.md) gibt die neue Fassung
    der Datei aus. Der Besitzer ersetzt den Inhalt der Datei in SharePoint, ohne sie umzubenennen, damit der Link
    bleibt.
  - **kontext-log und kontext-index:** Der Skill gibt die Zeile aus, der Besitzer trägt sie ein.
  - **Datei anlegen oder ins Archiv verschieben:** macht der Besitzer selbst.
- **Ganze Datei lesen:** Der Agent Builder hat keine Datei-Integration. Schlägt der Technik-Test dazu fehl, gibt der
  Skill nur den Vorschlag-Block aus.
- **Bestätigung je Aktion in der Laufumgebung Microsoft Copilot:** Die Doku nennt keine. Gib dem Agenten dort nur die
  Schreibaktionen auf Wissensdateien und die drei Tabellen, nichts, was sendet oder teilt.
- **Teams-Gruppenchats:** Ein Copilot-Studio-Agent (Standard) kann dort kein Wissen nutzen, das die Anmeldung der
  Person braucht, etwa SharePoint. Er geht dafür nur im Einzelchat.
- **ZIP im Chat:** `.zip` steht nicht in der Liste der Datei-Typen. Lade die Dateien einzeln hoch.

## Im Chat: hochladen und Doku nachschlagen

- **Hochladen:** in einem normalen Chat in Copilot Chat (nicht im Agenten) im Eingabefeld auf **+** › **Upload images
  and files**; mehrere Dateien auf einmal gehen
  ([Inhalte hinzufügen](https://support.microsoft.com/en-us/microsoft-365-copilot/add-content-to-microsoft-365-copilot-chat-prompts)).
  Für Arbeitskonten nimmt der Chat unter anderem `.md`, `.docx`, `.xlsx`
  und `.csv` an
  ([Datei-Upload](https://support.microsoft.com/en-us/topic/file-upload-in-microsoft-copilot-8b7bf432-9576-4b16-9dee-6c19a4169e62)).
- **Doku nachschlagen:** Copilot Chat kann Antworten mit einer Websuche über Bing ergänzen, solange die IT das nicht
  abgeschaltet hat. Dann ist der Schalter **Web content** an; die Person schaltet ihn unter **Settings** ›
  **Personalization** › **Advanced**. So kann die KI Klickwege in der Microsoft-Doku prüfen.

## Noch offen

Das sagt die Doku nicht. Triffst du auf einen dieser Punkte, probier ihn aus. Rate nicht. Die ersten drei klärt der
Technik-Test.

- Ob der Agent Builder eine Wissensdatei aus SharePoint ganz und wörtlich liest.
- Ob ein Copilot-Studio-Agent eine `.md`-Datei über **Get file content** wörtlich und ganz liest.
- Ob ein Agent eine Excel-Datei mit mehreren Blättern ganz liest.
- Welche Datei-Typen SharePoint-Wissen genau liest und welche Copilot Studio als Wissen hochladen lässt. Im Zweifel
  `.docx`.
- Laufumgebung Microsoft Copilot: die Zeichengrenze der Anweisung, ob es eine Bestätigung je Werkzeug gibt und wo man
  zwischen eigenem Konto und Konto des Erstellers wählt.
- In welcher Laufumgebung eine Kopie aus dem Agent Builder landet.
- Ob Copilot Studio anweisungsartige Sätze in Wissensdateien ebenso filtert wie der Agent Builder.
- Persönliche Anweisung: die Zeichengrenze, ob sie im geteilten Agenten wirkt und ob **Try it** sie und das Gedächtnis
  nutzt.
- Ob Copilot im Seitenbereich von Word, Outlook und Excel einen eigenen Agenten aufrufen kann.
- Ob Copilot selbst, ohne Agent, Mails senden oder Dateien teilen kann und wo die IT das abschaltet.
- Ob ein geplanter Prompt einen eigenen Agenten aufrufen kann und dessen Skills und Wissen nutzt.
- Ob der Chat eine `.zip` trotzdem annimmt, wie viele Dateien er höchstens annimmt und ob Copilot eine genannte
  Doku-Seite ganz öffnet oder nur Suchtreffer nutzt.
