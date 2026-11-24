# Microsoft 365 Copilot

Stand: 24.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link. In der Doku heißt das Produkt inzwischen oft nur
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

## Einrichten Schritt für Schritt

Microsoft hat zwei Wege. Der **Agent Builder** steckt in Microsoft 365 Copilot und ist einfach, aber ohne Aktionen.
**Copilot Studio** ist ein eigenes Werkzeug mit Aktionen über Connectoren der Power Platform. In Copilot Studio läuft
jeder Agent in einer Laufumgebung (harness): „Microsoft Copilot“ (neu, mit Skills) oder „Standard“ (älter, ohne
Skills) ([Laufumgebungen](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview),
[Vergleich](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview)). Was vom Setup wo
geht (Belege stehen bei den Schritten):

| Baustein | Agent Builder | Copilot Studio |
| --- | --- | --- |
| Geteilter Agent mit Anweisung, Profil, Governance | ja | ja |
| Grenze der Anweisung | 8.000 Zeichen | 8.000 Zeichen (Standard), Microsoft Copilot [OFFEN] |
| Skills im Format `SKILL.md` | ja, bis 8 je Agent | nur in der Laufumgebung Microsoft Copilot |
| Wissensordner aus SharePoint oder OneDrive | ja | ja |
| Tabellen und Dateien schreiben | nein | ja, über Connector-Aktionen |
| Bestätigung vor jeder Aktion | entfällt, keine Aktionen | Standard: je Werkzeug; Microsoft Copilot [OFFEN] |

Nimm den Agent Builder, wenn das Team ohne Schreiben auskommt (der Besitzer trägt alles selbst ein, siehe „Was hier
nicht geht“). Nimm Copilot Studio, wenn der Agent Feedback-Log, kontext-log und kontext-index selbst pflegen soll.

1. **Vorher klären (Admin und Lizenz).**
   - Agent Builder: Die IT muss dir Agenten erlauben (Microsoft 365 Admin Center › **Agents** › **Settings** › **User
     access**, siehe Governance). Für SharePoint-Wissen, Mails und Teams brauchst du eine Copilot-Lizenz (siehe
     Lizenz). Skills gehen schon mit Copilot Chat ohne Zusatzlizenz
     ([Skill hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-skills)).
     Ist Restricted SharePoint Search an, geht SharePoint nicht als Wissen
     ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
   - Copilot Studio: Du brauchst eine Power-Platform-Umgebung, in der du Agenten bauen darfst. Umgebungen vom Typ
     „Dataverse for Teams“ gehen für die Laufumgebung Microsoft Copilot nicht. Eine eigene Copilot-Studio-Lizenz brauchst
     du dafür nicht, aber Bauen, Testen und Nutzen verbraucht Copilot Credits
     ([Vergleich](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview)). Welche
     Connectoren erlaubt sind, legt die IT in der Data Policy fest (siehe Governance). Damit das Team den Agenten in
     Teams installieren kann, muss die Organisation Power-Platform-Apps in Teams zulassen
     ([Teams und Copilot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams)).
2. **Agent anlegen und Anweisung einfügen.** Die Vorlage ist länger als 8.000 Zeichen, kürze sie vorher (siehe
   „Kürzen auf 8.000 Zeichen“).
   - Agent Builder: Copilot › **Agents & Skills** › **New agent** › **Skip to configure**. Dann **Name** (höchstens 30
     Zeichen), **Description** (höchstens 1.000) und **Instructions** (höchstens 8.000). Danach **Create** und
     **Share** (siehe Agent)
     ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents)).
   - Copilot Studio, Laufumgebung Microsoft Copilot: auf [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com/)
     auf der Startseite die Karte für einen neuen Agenten wählen, dann Reiter **Build** › Bereich **Instructions** ›
     Text einfügen › **Save**
     ([Starten](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-first-bot),
     [Anweisung](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-instructions)).
     [OFFEN: Zeichengrenze der Anweisung in dieser Laufumgebung]
   - Copilot Studio, Laufumgebung Standard: Startseite › **Other ways to build**. Im Agenten **Overview** › Bereich
     **Instruction** › **Edit** › **Save**, höchstens 8.000 Zeichen
     ([Agent anlegen](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-first-bot)).
   - Oder erst im Agent Builder bauen und dort über **...** › **Copy to Copilot Studio** übernehmen. Mit kommen Name,
     Beschreibung, Anweisung sowie SharePoint-Dateien, -Ordner und Webseiten als Wissen. Hochgeladene Dateien lädst du
     neu hoch; Skills stehen nicht in der Liste dessen, was mitkommt. Das Kopieren braucht eine Copilot-Studio- oder
     Copilot-Lizenz und das Recht „Dataverse“ in der Microsoft-365-Lizenz
     ([Kopieren](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/copy-agent-to-copilot-studio)).
     [OFFEN: in welcher Laufumgebung die Kopie landet]
3. **Profil und Governance-Handbuch als Wissen.**
   - Agent Builder: **Configure** › **Knowledge** › **Upload**. Markdown (`.md`) steht nicht in der Liste der
     Datei-Typen, `.docx` und `.txt` schon. Speichere beide Dateien deshalb als `.docx` oder `.txt`. Höchstens 20
     hochgeladene Dateien; jeder, der den Agenten nutzt, bekommt Antworten daraus
     ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
   - Copilot Studio (Microsoft Copilot): Reiter **Build** › **Knowledge** › im Dialog **Add knowledge** die Datei ins
     Upload-Feld ziehen
     ([Wissen in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/knowledge-add-existing-copilot)).
     Die Laufumgebung bringt einen eingebauten Skill für Markdown-Dateien mit
     ([Skills in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview)).
     [OFFEN: welche Datei-Typen Copilot Studio als Wissen hochladen lässt; im Zweifel `.docx`]
   - In beiden Fällen gehören Grenzen und Ampel zusätzlich kurz in die Anweisung (siehe Agent).
4. **Integrationen verbinden.**
   - **Wissensordner:** Agent Builder: **Configure** › **Knowledge** › **Browse** (Attach cloud files) oder **Enter
     URL** mit einem SharePoint-Link, der den Sitepfad enthält und keine Parameter hat. Höchstens 100 SharePoint-Dateien
     und 50 OneDrive-Dateien je Agent; jede Person sieht nur, was sie selbst lesen darf
     ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
     Copilot Studio: **Build** › **Knowledge** › **SharePoint** oder **OneDrive for Business**. Bei OneDrive höchstens 5
     Einträge je Auswahl, ein Ordner zählt als ein Eintrag
     ([Wissen in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/knowledge-add-existing-copilot)).
   - **Tabellen lesen** (kontext-index, kontext-log, Feedback-Log): Im Agent Builder als Wissen. Excel-Dateien gehen
     (`.xlsx` bis 30 MB beim Hochladen), Microsoft rät aber, die Daten in **einem** Blatt zu halten. Eine
     SharePoint-Liste geht genau einmal je Agent, bis 20.000 Zeilen: **Knowledge** › **Browse** › **Recent lists** oder
     der direkte Link der Liste, keine gefilterte Ansicht
     ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
     Der kontext-index hat fünf Tabs, deshalb steht er zusätzlich in der Anweisung (siehe Wissensbasis).
     [OFFEN: ob ein Agent eine Excel-Datei mit mehreren Blättern ganz liest] In Copilot Studio liest die Aktion **List
     rows present in a table** des Connectors Excel Online (Business) eine Excel-Tabelle, standardmäßig nur bis 256
     Zeilen, mehr mit eingeschalteter Paginierung
     ([Excel-Connector](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/)).
   - **Tabellen schreiben (nur Copilot Studio):** **Build** › **Tools** › **Add a tool** › Reiter **Connectors** ›
     Connector wählen › **Add**. Bei Connectoren mit vielen Aktionen wählst du nur die nötigen aus
     ([Werkzeug hinzufügen](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/add-tools-custom-agent)).
     Excel Online (Business): **Add a row into a table** für kontext-log und Feedback-Log, **Update a row** für eine
     Zeile im kontext-index (findet die Zeile über eine Schlüsselspalte und ändert nur den ersten Treffer). Die Daten
     müssen in der Datei als Tabelle angelegt sein; die Datei darf höchstens 25 MB groß sein. Änderungen können bis 30
     Sekunden verzögert ankommen, und niemand soll gleichzeitig von Hand in dieselbe Datei schreiben
     ([Excel-Connector](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/)). Für eine SharePoint-Liste:
     **Create item** und **Update item**
     ([SharePoint-Connector](https://learn.microsoft.com/en-us/connectors/sharepointonline/)).
     **Delete a row** und **Delete item** wählst du nicht aus. Damit der Agent nur in diese Tabellen schreibt, legst du
     im Werkzeug unter **Inputs** Datei und Tabelle fest
     ([Werkzeuge verwalten](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/tools-manage)).
   - **Dateien lesen und schreiben (nur Copilot Studio):** SharePoint-Connector mit **Get file content** (ganze Datei),
     **Create file**, **Update file**, **Move file** (ins Archiv) und **List folder**
     ([SharePoint-Connector](https://learn.microsoft.com/en-us/connectors/sharepointonline/)). [OFFEN: ob der Agent eine
     `.md`-Datei über **Get file content** wörtlich und ganz liest] Das prüft der Technik-Test.
   - **Mit wessen Konto:** Der Agent Builder liest immer mit den Rechten der fragenden Person. Mails kommen nur aus dem
     eigenen Postfach; wer deinen geteilten Agenten nutzt, bekommt deine Mails nicht
     ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
     Copilot Studio, Standard: je Werkzeug **Authentication** auf **End user** (Standard, jede Person mit ihrem Konto)
     oder **Maker-provided** (dein Konto für alle). Für Schreibwerkzeuge **End user** lassen, dann gelten die
     SharePoint-Rechte der Person
     ([Werkzeuge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent)). Copilot Studio,
     Microsoft Copilot: Meldet sich ein Werkzeug mit dem Konto jeder Person an, richtet sie ihre Verbindung beim ersten
     Aufruf selbst ein
     ([Werkzeug hinzufügen](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/add-tools-custom-agent)).
     [OFFEN: wo man in dieser Laufumgebung zwischen eigenem Konto und Konto des Erstellers wählt] Auslöser laufen immer
     mit dem Konto des Erstellers (siehe Automatisierungen).
   - **Freigabe vor Aktionen:** Copilot Studio, Standard: Werkzeug › **Details** › **Ask the end user before running**
     auf **Yes** stellen; die Voreinstellung ist **No**
     ([Werkzeuge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent)). [OFFEN: ob die
     Laufumgebung Microsoft Copilot eine Bestätigung je Werkzeug hat] Die Freigabe-Stopps der Ampel in der Anweisung
     gelten zusätzlich, sind aber nur eine Anweisung, keine Sperre.
   - **Outlook, Teams, CRM:** Im Agent Builder als Wissen: **Knowledge** › Suchfeld › **My emails** (das ganze eigene
     Postfach), Teams mit bis zu 5 Chats und 5 Besprechungen oder **My Teams chats and meetings**, ein CRM über
     Copilot-Connectoren, die der Admin einschaltet. Dynamics 365 und Power Apps gehen über „Business Applications in
     Work IQ“ und nur lesend
     ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
     In Copilot Studio gibt es dafür Connectoren, etwa Office 365 Outlook zum Senden von Mails
     ([Werkzeuge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent)). Senden ist laut
     Ampel nie ohne Freigabe; sperr es nach Governance.
5. **Skills anlegen und anhängen.**
   - Agent Builder: Skills im Format `SKILL.md` gehen. Skill-Ordner aus der [Skill-Vorlage](../2-skills/vorlage-skill.md)
     als `.zip` packen (`SKILL.md` mit `name` und `description` im YAML-Kopf, Anleitung unter 20.000 Zeichen), dann
     **Configure** › **Skills** › **Add** › `.zip` hochladen › Name, Beschreibung und Dateien prüfen › im Reiter **Try
     it** testen
     ([Skill hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-skills)).
     Grenzen siehe Skills.
   - Copilot Studio, Microsoft Copilot: **Build** › **Skills** › **Add skill** › **Upload a skill**. Es geht eine
     `.md`-Datei mit YAML-Kopf oder eine `.zip` mit `SKILL.md`
     ([Skill hochladen](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing)).
   - Copilot Studio, Standard: kennt keine Skills
     ([Vergleich](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview)). Dann gilt der
     Rückfall aus Schritt 1: jeder Skill als eigene Wissensdatei, in der Anweisung beim Namen genannt. [OFFEN: ob
     Copilot Studio anweisungsartige Sätze in Wissensdateien ebenso filtert wie der Agent Builder (siehe Agent)]
   - Danach den Skill im kontext-index eintragen (Tab Aufgaben).
6. **Aktionen abschalten.** Der Agent Builder hat keine Aktionen. In Copilot Studio sperrt die IT, was rot ist, in der
   Data Policy je Connector-Aktion (siehe [Governance](#governance)). Im Werkzeug selbst wählst du nur die Aktionen aus,
   die der Skill braucht.
7. **Testen.** Agent Builder: Reiter **Try it**, mit **New chat** neu beginnen (siehe Skills). Copilot Studio
   (Microsoft Copilot): Reiter **Preview** zum Ausprobieren, Reiter **Evaluate** für Testsätze
   ([Vergleich](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview)). Dann den
   [Technik-Test](../ablauf-fuer-die-ki.md) (Schritt 4); im Agent Builder gilt bei allen Schreib-Zeilen gleich
   die Rückfallebene. Zum Schluss den Copilot-Studio-Agenten freigeben: **Channels** › Kachel **Microsoft 365 and
   Microsoft Teams** › **Make agent available in Microsoft Copilot** › **Add channel**, dann **Availability options** ›
   **Show to my teammates and shared users**
   ([Teams und Copilot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams)).

## Kürzen auf 8.000 Zeichen

Die [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md) haben leer 8.001 Zeichen, das Feld nimmt höchstens
8.000 ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents)).
Kürze in dieser Reihenfolge:

1. Streich den Abschnitt „## Dateien und konkurrierende Skills“ ganz (893 Zeichen). Er betrifft eingebaute Datei-Skills
   und persönliche Skills. Danach liegt die Vorlage bei rund 7.100 Zeichen plus die ausgefüllten Platzhalter.
2. Reicht das nicht und kann der Agent nicht schreiben (Agent Builder): Streich die Stellen zum Feedback-Skill (den
   Abschnitt „## Feedback“ und die Ausnahme zum Feedback-Log unter „## Datenquellen und Integrationen“). Setz dafür einen
   Satz ein, der das Feedback als Vorschlag zum Kopieren ausgeben lässt, etwa: „Feedback mit Dauerwirkung gibst du als
   fertige Zeile für das Feedback-Log aus; der Besitzer trägt sie ein. Behaupte nie, dass etwas künftig gilt.“
3. Nie streichen: die Regeln aus „## Wichtige Regeln“ und die Ampel (Schritt 4 unter „## Ausführung“).

Steht der kontext-index zusätzlich in der Anweisung (siehe Wissensbasis), zählt er zu den 8.000 Zeichen. Sag nach dem
Kürzen, was weggefallen ist.

## Was hier nicht geht und was du stattdessen tust

- **Der Agent Builder schreibt nichts:** keine Aktionen, also kein Eintrag in Tabellen und kein Ersetzen von Dateien
  ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents)).
  Stattdessen gibt der Skill aus, was geschrieben werden soll, und der Besitzer trägt es selbst ein:
  - **Feedback-Log:** Der [Feedback-Skill](../5-lernschleife/skill-feedback.md) gibt die fertige Zeile mit den Spalten
    aus [feedback-log.csv](../5-lernschleife/vorlage-feedback-log.csv) aus. Der Besitzer fügt sie in die Tabelle ein.
  - **kontext-einpflegen:** Der Skill [kontext-einpflegen](../3-wissensbasis/skill-kontext-einpflegen.md) gibt die neue Fassung
    der Datei aus. Der Besitzer ersetzt den Inhalt der Datei in SharePoint, ohne sie umzubenennen, damit der Link
    bleibt.
  - **kontext-log und kontext-index:** Der Skill gibt die Zeile aus, der Besitzer trägt sie ein.
  - **Datei anlegen oder ins Archiv verschieben:** macht der Besitzer selbst.
- **Ganze Datei lesen:** Der Agent Builder hat keine Datei-Integration. [OFFEN: ob er eine Wissensdatei aus SharePoint
  ganz und wörtlich liest] Schlägt der Technik-Test fehl, gibt der Skill nur den Vorschlag-Block aus.
- **Excel mit mehreren Blättern:** Microsoft rät zu einem Blatt je Arbeitsmappe
  ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
  Der kontext-index hat fünf Tabs. Deshalb steht er zusätzlich in der Anweisung (siehe Wissensbasis).
- **Bestätigung je Aktion in der Laufumgebung Microsoft Copilot:** [OFFEN] Bis das geklärt ist, gibst du dem Agenten
  dort nur die Schreibaktionen auf Wissensdateien und die drei Tabellen, nichts, was sendet oder teilt.
- **Teams-Gruppenchats:** Ein Copilot-Studio-Agent (Standard) kann dort kein Wissen nutzen, das die Anmeldung der
  Person braucht, etwa SharePoint. Er geht dafür nur im Einzelchat
  ([Teams und Copilot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams)).

## Agent

- **Anlegen:** ein geteilter Agent aus dem Agent Builder: Copilot › **Agents & Skills** › **New agent** › **Skip to
  configure**. Die [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md) kommen ins Feld **Instructions**,
  höchstens 8.000 Zeichen. Danach **Create** › **Share** mit dem Team (Rolle **Can chat**; Besitzer bekommen **Can edit**)
  ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents),
  [Agent teilen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-share-manage-agents)).
- **Anweisungen nie in Wissensdateien auslagern:** Microsoft behandelt Wissen nicht als Anweisung. Ein Schutzfilter kann
  anweisungsartige Sätze darin blockieren, kürzen oder bereinigen, und jeder mit Schreibrecht an der Datei könnte den
  Agenten umsteuern ([Anweisungen schreiben](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-instructions)).
- **Profil und Governance:** Das [Profil](../1-agent/vorlage-profil.md) und das
  [Governance-Handbuch](../4-governance/vorlage-governance-handbuch.md) hängst du als Wissen an den Agenten (**Configure** ›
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

- **Anlegen im Agent Builder:** Skill-Ordner aus der [Skill-Vorlage](../2-skills/vorlage-skill.md) als `.zip` packen,
  dann Agent › **Configure** › **Skills** › **Add** › `.zip` hochladen. Nie als Wissensdatei
  ([Skills in Agenten](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-skills),
  [Skill hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-skills)).
- **Grenzen im Agent Builder:** höchstens 8 Skills je Agent, `.zip` bis 50 MB, Anleitung unter 20.000 Zeichen, nur
  `SKILL.md` allein geht nicht. Ein Skill gilt nur in seinem Agenten. Mit Information Barriers (Purview) können nur Admins
  Skills einbauen.
- **Copilot Studio:** Agent › Reiter **Build** › **Skills** › **Add skill** › **Upload a skill**. Welche Skill-Arten
  gehen, hängt von der Laufumgebung (harness) des Agenten ab
  ([Skills in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview)).
- **Feedback-Log:** eine Tabelle für den [Feedback-Skill](../5-lernschleife/skill-feedback.md) (Kopfzeile in
  [feedback-log.csv](../5-lernschleife/vorlage-feedback-log.csv)), z. B. Excel auf SharePoint oder eine SharePoint-Liste. Ein Agent aus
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
  [Vorlage](../3-wissensbasis/vorlage-kontextdatei.md) als `.docx` speichern. [OFFEN: welche Datei-Typen SharePoint-Wissen genau liest]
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
  Den Auftrag beschreibst du wie in [Automatisierungen](../6-automatisierungen/README.md).
- **Mit wessen Rechten:** Auslöser in Copilot Studio nutzen nur die Anmeldung des Erstellers; wer den Agenten nutzt, kommt
  so an dessen Daten. Ein geteilter Flow nutzt die eingebauten Verbindungen seines Erstellers, außer eine Verbindung ist
  auf „Provided by run-only user“ gestellt ([Flow teilen](https://learn.microsoft.com/en-us/power-automate/create-team-flows)).
- **Kosten:** Jeder Auslöser verbraucht Copilot Credits. Ein kurzer Takt kostet viele Credits.
- **Geplante Prompts:** brauchen eine Lizenz und gehen zunächst nicht in Teams, Outlook und mobil.
  [OFFEN: ob ein geplanter Prompt einen eigenen Agenten aufrufen kann]
  [OFFEN: ob ein geplanter Prompt Skills und Wissen des Agenten nutzt]
- **Klein anfangen:** Eine wiederkehrende Prüfung erst von Hand im Agenten laufen lassen, später als Copilot-Studio-Agent
  mit Auslöser „Recurrence“ oder als geplanten Prompt.

## Der Start in Copilot

Wie du startest, steht in [Schritt 0](../0-START-HIER.md). Für Copilot gilt dabei: Öffne einen **normalen Chat** in
Copilot Chat (nicht den Agenten). Hochladen: im Eingabefeld auf **+** › **Upload images
and files**; mehrere Dateien auf einmal gehen
([Inhalte hinzufügen](https://support.microsoft.com/en-us/microsoft-365-copilot/add-content-to-microsoft-365-copilot-chat-prompts)).
Für Arbeitskonten nimmt der Chat unter anderem `.md`, `.docx`, `.xlsx` und `.csv` an; `.zip` steht nicht in der Liste
der Datei-Typen
([Datei-Upload](https://support.microsoft.com/en-us/topic/file-upload-in-microsoft-copilot-8b7bf432-9576-4b16-9dee-6c19a4169e62)).
Entpack das ZIP deshalb vorher und lade zuerst den [Ablauf](../ablauf-fuer-die-ki.md) und diese Seite hoch, die Vorlagen
dann, wenn die KI sie braucht.
[OFFEN: ob der Chat eine `.zip` trotzdem annimmt] [OFFEN: wie viele Dateien ein Chat höchstens annimmt]

**Doku nachschlagen:** Copilot Chat kann Antworten mit einer Websuche über Bing ergänzen, solange die IT das nicht
abgeschaltet hat. Dann ist der Schalter **Web content** an; die Person schaltet ihn unter **Settings** ›
**Personalization** › **Advanced**
([Websuche](https://learn.microsoft.com/en-us/copilot/microsoft-365/manage-public-web-access)).
So kann die KI Klickwege in der Microsoft-Doku prüfen. Für die Suchanfrage an Bing gilt der Vertrag zur
Auftragsverarbeitung nicht (siehe Governance). [OFFEN: ob Copilot eine genannte Doku-Seite ganz öffnet oder nur
Suchtreffer nutzt]

Die KI führt dich durch Agent, erste Skills und Wissen; alles Weitere kommt in den Agenten oder die
SharePoint-Bibliothek.
