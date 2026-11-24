# Claude

Stand: 24.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link.

**Kurz:** Claude hat eine eingebaute Skill-Funktion, Connectors mit Rechten je Werkzeug, die der Owner für alle festlegt,
und geplante Aufgaben, die in der Cloud laufen. Der Agent ist ein gemeinsames Projekt mit Projektanweisung und
Projektwissen. Schwierig ist die Anweisung für alle: Sie hat höchstens 3.000 Zeichen, und Mitglieder sehen sie nicht. Eure
Daten liegen in den USA, und geplante Läufe kommen an Werkzeuge, die vorher fragen sollen, unter Umständen nicht heran.

**Tarif:** Team oder Enterprise. Nur dort gibt es die Anweisung für alle und die zentralen Schalter für Connectors, Skills
und Gedächtnis ([Doku](https://support.claude.com/en/articles/14546867-set-organization-instructions)). Beide fallen unter
die Commercial Terms, in die der Vertrag zur Auftragsverarbeitung (DPA) automatisch eingebunden ist
([Doku](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa)).

## Einrichten Schritt für Schritt

Die Schritte folgen der Reihenfolge des Setups. Was „Owner“ heißt, macht der Owner oder Primary Owner der Organisation.

1. **Vorher einschalten (Owner).**
   - Code-Ausführung: Organization settings › Capabilities › „Code execution and file creation“ an. Ohne sie lädt Claude
     keine XLSX-Dateien
     ([Dateien erstellen](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude),
     [Hochladen](https://support.claude.com/en/articles/8241126-upload-files-to-claude)).
   - Skills: Organization settings › Plugins & skills › Reiter „Policy“ › „Cloud code execution and file creation“ und
     „Skills“ an. Ohne Code-Ausführung laufen keine Skills
     ([Doku](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization)).
   - Websuche: Organization settings › Capabilities. Danach schaltet jede Person sie im Chat über „+“ › „Web search“ ein
     ([Doku](https://support.claude.com/en/articles/10684626-enable-and-use-web-search)).
   - Connectors: Organization settings › Connectors › „Browse connectors“ › Connector wählen › „Add to your team“. Erst
     danach kann sich eine Person anmelden
     ([Doku](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).
2. **Projekt anlegen und Anweisungen eintragen.** Links „Projects“ › „+ New Project“ › Name und Beschreibung › „Share
   with your broader organization“ (Claude sieht Name und Beschreibung nicht). Dann im Projekt „Set project instructions“
   › die ausgefüllten [Anweisungen des Agenten](../1-agent/anweisungen-des-agenten.md) einfügen › „Save instructions“
   ([Projekte](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)). Über „Share“ neben
   dem Projektnamen stellst du „General access“ auf „Everyone at [your organization]“, die Rolle „Can edit“ bekommen nur
   die Pfleger ([Teilen](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)).
   Zeichengrenze der Projektanweisung: [OFFEN: in der Doku nicht genannt; die Vorlage hat leer rund 8.000 Zeichen. Prüf
   nach dem Speichern, ob der ganze Text drin ist, sonst Kürzungsregel unten].
3. **Profil und Governance-Handbuch ins Projektwissen.** Rechts im Projekt „+“ › das ausgefüllte
   [Abteilungsprofil](../1-agent/abteilungsprofil.md) und das [Governance-Handbuch](../4-governance/governance-handbuch.md)
   hochladen ([Projekte](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)). Eine Datei
   im Projekt darf höchstens 30 MB haben
   ([Hochladen](https://support.claude.com/en/articles/8241126-upload-files-to-claude)).
4. **Integrationen verbinden.**
   - **Dateien und Tabellen bei Google:** „Google Drive“ sucht und liest Docs, Sheets, PDFs und Office-Dateien, lädt
     Dateien hoch, legt Ordner an, verschiebt und löscht in den Papierkorb. Inhalte bestehender Dateien ändern steht dort
     nicht. Dafür gibt es die Connectors „Google Docs“ und „Google Sheets“: Claude legt Dateien an und bearbeitet sie live
     in einem Bereich neben dem Chat, im Web in Chrome oder in Claude Desktop mit eingeschaltetem eingebautem Browser
     ([Google Workspace](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)). Ob Claude
     dort genau eine Zeile anhängt: [OFFEN: Doku nennt nur Bearbeiten allgemein; im Technik-Test prüfen].
   - **Dateien und Tabellen bei Microsoft:** „Microsoft 365“ liest Outlook, Kalender, OneDrive, SharePoint und Teams,
     darunter Word, Excel, PDF und .md, .csv. Schreiben geht nur, wenn die Organisation die Write tools einschaltet und
     ein Microsoft-Entra-Administrator zustimmt. Dann legt Claude Dateien in OneDrive und SharePoint an und aktualisiert
     sie ([Verbinden](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365),
     [Einrichten](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector)). Einzelne Zeilen
     in Excel ändern: [OFFEN: in der Doku nicht beschrieben].
   - **Rechte je Werkzeug (Owner):** Organization settings › Connectors › Connector wählen › Reiter „Tools“. Je Gruppe
     oder Werkzeug „Always allow“, „Needs approval“ oder „Blocked“; das gilt für alle. Siehst du keine Werkzeuge, verbinde
     den Dienst erst mit deinem eigenen Konto
     ([Doku](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)). Was du
     wie einstellst, steht unter Governance.
   - **Jede Person verbindet ihr eigenes Konto:** Customize › Connectors › „+“ neben Connectors › Connector wählen ›
     „Connect“ › anmelden. Im Chat schaltest du ihn über „+“ › „Connectors“ ein. Claude kann nie mehr, als das Konto der
     Person im Quellsystem darf
     ([Doku](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).
   - **Mail und Kalender:** „Gmail“ und „Google Calendar“ oder „Microsoft 365“. Gmail kann senden, antworten und
     weiterleiten, der Kalender Termine anlegen, ändern und löschen. Außerhalb des Auto-Modus fragt Claude vorher; im
     Auto-Modus nur, wenn eine Prüfung anschlägt oder die Organisation eine Freigabe verlangt. Stell deshalb die Ampel
     über die Rechte je Werkzeug ein
     ([Google Workspace](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)).
   - **CRM:** im Verzeichnis unter „Browse connectors“ suchen, zum Beispiel „Salesforce (Beta)“; jede Person meldet sich
     mit ihrem eigenen Konto an
     ([Salesforce](https://support.claude.com/en/articles/16952184-set-up-salesforce-in-claude-for-your-organization)).
5. **Wissensordner anbinden.** Zwei Wege:
   - **Projektwissen:** Die Dateien des Wissensordners rechts im Projekt über „+“ hochladen. Die Doku nennt als Dateitypen
     unter anderem TXT, CSV und XLSX, .md nennt sie nicht: [OFFEN: ob .md angenommen wird; sonst als .txt speichern]
     ([Hochladen](https://support.claude.com/en/articles/8241126-upload-files-to-claude)). Ändern darf nur, wer „Can edit“
     hat ([Teilen](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)).
   - **Connector:** Der Agent liest den Ordner im Chat über Google Drive oder Microsoft 365 mit dem Konto der Person.
     Google-Drive-Dateien ins Projektwissen holen geht nur in privaten Projekten, in geteilten ist die Option aus
     ([Google Workspace](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)).
6. **Skills hochladen und für alle bereitstellen (Owner).** Je Skill einen Ordner mit dem Namen des Skills und darin
   `SKILL.md`, oben mit `name` (höchstens 64 Zeichen) und `description` (höchstens 200 Zeichen); der Ordner liegt im ZIP
   ganz oben ([Skill bauen](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)). Dann
   Organization settings › Plugins & skills › „Add“ › „Upload a skill“ › ZIP wählen. Bereitgestellte Skills sind sofort
   für alle an ([Doku](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization)).
   Vorlagen: [Skill-Vorlage](../2-skills/skill-vorlage.md), [Feedback-Skill](../5-lernschleife/feedback-skill.md),
   [kontext-einpflegen](../3-wissensbasis/kontext-einpflegen.md), [kontext-pflege](../3-wissensbasis/kontext-pflege.md).
7. **Abschalten (Owner).** „Rate chats“, „User-created skills“, die Cowork-Einstellung „Allow ‚Always allow‘ for connector
   tools“ und das Gedächtnis stellst du so ein, wie es unter Governance steht.
8. **Testen.** Den [Technik-Test](../anleitung/technik-test-und-testfaelle.md) machst du in einem neuen Chat im
   gemeinsamen Projekt. Skills testest du wie unter Skills › Testen beschrieben.

**Kürzungsregel:** Speichert das Feld die Anweisungen nicht ganz, streich zuerst in der Vorlage den Abschnitt „## Dateien
und konkurrierende Skills“ (893 Zeichen). Die Ampel und „## Wichtige Regeln“ streichst du nie.

## Was hier nicht geht und was du stattdessen tust

- **Zeichengrenze der Projektanweisung unbekannt:** [OFFEN: in der Doku nicht genannt]. Prüf nach dem Speichern das Ende
  des Textes. Fehlt etwas, nimm die Kürzungsregel oben
  ([Projekte](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)).
- **Agent ändert Dateien im Projektwissen:** [OFFEN: in der Doku nicht beschrieben; dort ändern Personen mit „Can edit“].
  Stattdessen gibt der Skill die neue Fassung aus, und der Besitzer ersetzt die Datei im Projekt
  ([Teilen](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)).
- **Agent schreibt nicht in kontext-index, kontext-log oder Feedback-Log:** Leg die Tabellen als Google Sheets an und
  verbinde „Google Sheets“, oder als Excel auf SharePoint mit den Write tools von Microsoft 365. Klappt das Schreiben im
  Technik-Test nicht, gibt der Skill die neue Zeile aus, und der Besitzer trägt sie ein
  ([Google Workspace](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors),
  [Microsoft 365](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365)).
- **Schreibrecht nur auf bestimmte Tabellen:** Die Doku beschreibt Rechte je Werkzeug, nicht je Datei. Claude arbeitet
  mit dem Konto der Person und darf nie mehr als sie im Quellsystem. Stell schreibende Werkzeuge auf „Needs approval“,
  damit jede Änderung vorher bestätigt wird, und gib Bearbeitungsrecht im Ablagesystem nur den Besitzern
  ([Doku](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).
- **Google-Drive-Ordner im geteilten Projekt:** Ins Projektwissen eines geteilten Projekts holst du keine Drive-Dateien.
  Lad die Dateien hoch oder lass den Agenten über den Connector im Chat lesen
  ([Google Workspace](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)).
- **Live-Bearbeitung von Docs und Sheets:** geht nur im Web in Chrome und in Claude Desktop mit eingebautem Browser.
  Sonst öffnest du die Datei über „Open in Google“ auf der Dateikarte und änderst sie selbst
  ([Google Workspace](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)).
- **Skill-Beschreibung zu lang:** `description` hat höchstens 200 Zeichen. Kürz die Beschreibung aus der Skill-Vorlage
  vor dem Hochladen, zum Beispiel auf eine typische Anfrage
  ([Skill bauen](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)).

## Agent

- **Anlegen:** ein gemeinsames Projekt, beim Anlegen „Public“, dann nutzt es die ganze Organisation. Die
  [Anweisungen des Agenten](../1-agent/anweisungen-des-agenten.md) kommen in die Projektanweisung (im Projekt „Set project
  instructions“); sie gilt in allen Chats des Projekts. Zeichengrenze der Projektanweisung: [OFFEN: in der Doku nicht
  genannt]. Das [Profil](../1-agent/abteilungsprofil.md) und das
  [Governance-Handbuch](../4-governance/governance-handbuch.md) legst du als Dateien ins Projektwissen (rechts im Projekt
  „+“) ([Projekte](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)).
- **Teilen:** Das Projekt wirkt nur in Chats dieses Projekts. Ändern darf nur, wer „Can edit“ hat; alle anderen bekommen
  „Can view“. Auch „Can view“ sieht Inhalt, Wissen und Anweisungen des Projekts
  ([Teilen](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)).
- **Mit wessen Konto der Agent arbeitet:** Der Owner gibt Connectors frei, jede Person meldet sich danach selbst an. Die
  Rechte in Claude können nur einschränken, was das Quellsystem der Person ohnehin erlaubt
  ([Connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).
- **Anweisung für alle:** Organization settings › Organization and access › Organization instructions › „Save changes“.
  Höchstens 3.000 Zeichen. Nur Owner und Primary Owner setzen und sehen sie, Mitglieder nicht. Änderungen brauchen bis zu
  einer Stunde ([Doku](https://support.claude.com/en/articles/14546867-set-organization-instructions)).
- **Persönliche Anweisung:** Jede Person selbst: Initialen unten links › Settings › Your Claude (ältere Ansicht: Account) ›
  Instructions. Widerspricht sie der Anweisung für alle, gilt die Anweisung für alle. Zeichengrenze: [OFFEN: in der Doku
  nicht genannt] ([Doku](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features),
  [Vorrang](https://support.claude.com/en/articles/14546867-set-organization-instructions)).

## Skills

- **Anlegen:** Vorlage und Anleitung: [Skill-Vorlage](../2-skills/skill-vorlage.md),
  [Skill erstellen](../2-skills/skill-erstellen.md). Der Owner lädt hoch: Organization settings › Plugins & skills › Add ›
  Upload a skill (ZIP mit `SKILL.md`). Vorher unter Plugins & skills › Policy „Cloud code execution and file creation“ und
  „Skills“ einschalten, ohne Code-Ausführung laufen keine Skills
  ([Doku](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization)).
- **Wer sie hat:** Bereitgestellte Skills gelten sofort für alle. Eine Person kann sie unter Customize › Skills für sich
  ausschalten, aber nicht löschen ([Nutzung](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).
- **Feedback-Log:** Das [Feedback-Log](../5-lernschleife/feedback-log.csv) ist eine Tabelle in einem Tool, das über einen
  Connector verbunden ist. Unter den Rechten je Werkzeug: Eintrag anlegen „Always allow“, ändern und löschen „Blocked“. Ob
  der Connector Anlegen und Löschen als getrennte Werkzeuge anbietet: [OFFEN: je Connector prüfen]
  ([Connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).
- **Testen:** in einem neuen Chat außerhalb des gemeinsamen Projekts, vor der ersten Nachricht im Menü „+“ „Memory“
  ausschalten. Kein Inkognito-Chat: Dort kann Claude keinen Code ausführen, also laufen keine Skills. Wissen wandert
  zwischen Chats nur über das Projektwissen ([Inkognito und Memory](https://support.claude.com/en/articles/12260368-use-incognito-chats),
  [Projekte](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)).
- **Prüfen lassen:** je Prüfung ein neuer Chat mit „Memory“ aus, nur mit Ergebnis und Kriterien. Der neue Chat kennt den
  Verlauf des alten nicht. Ob Claude im Chat einen Prüfer selbst als zweiten Agenten starten kann: [OFFEN: in der Doku für
  Claude nicht beschrieben] ([Memory aus](https://support.claude.com/en/articles/12260368-use-incognito-chats)).

## Wissensbasis

- **Wissensordner:** Die Textdateien aus der [Wissensbasis](../3-wissensbasis/README.md) kommen ins Projektwissen des
  gemeinsamen Projekts (rechts im Projekt „+“), eine Datei je Thema. Sie wirken nur in Chats dieses Projekts. Ändern darf
  nur, wer „Can edit“ hat ([Projekte](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects),
  [Teilen](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)).
- **Größe:** Wird das Wissen zu groß, schaltet Claude auf Suche um und liest dann nicht mehr jede Datei ganz. Höchstens
  30 MB je Datei im Projekt, die Zahl der Dateien ist frei, solange alles ins Kontextfenster passt
  ([Hochladen](https://support.claude.com/en/articles/8241126-upload-files-to-claude)). Mit Suche fasst das Projekt bis zu
  zehnmal so viel ([RAG](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects)).
- **kontext-index:** als Datei ins Projektwissen; den Index zusätzlich in die Projektanweisung, die in allen Chats des
  Projekts gilt. [OFFEN: ob der Agent Dateien im Projektwissen ändern kann; sonst kontext-index und kontext-log über einen
  Connector anbinden wie das Feedback-Log]

## Governance

Alles stellt der **Owner** (oder Primary Owner) ein. Die Person selbst kann nur enger stellen, nie weiter.

- **Ampel als Text:** kurz in die Anweisung für alle und vollständig im
  [Governance-Handbuch](../4-governance/governance-handbuch.md) im Projektwissen, weil Mitglieder die Anweisung für alle
  nicht sehen ([Doku](https://support.claude.com/en/articles/14546867-set-organization-instructions)).
- **Rot und Gelb als Sperre:** Organization settings › Connectors › Connector wählen › Reiter „Tools“. Je Werkzeug
  „Always allow“, „Needs approval“ oder „Blocked“; das gilt für alle, keine Person kann es übersteuern. Rot = „Blocked“:
  jedes Werkzeug, das sendet, antwortet, weiterleitet, löscht, teilt, einlädt, veröffentlicht oder bezahlt. Gelb =
  „Needs approval“: Termin anlegen oder bestehende Daten ändern
  ([Doku](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).
- **Connectors freigeben:** Organization settings › Connectors › „Browse connectors“ › „Add to your team“
  ([Doku](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).
- **Cowork:** „Allow ‚Always allow‘ for connector tools“ unter Organization settings › Cowork › Permissions bleibt aus;
  Standard: aus. Ist es aus, fragt Claude bei schreibenden Werkzeugen je Aufgabe
  ([Doku](https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans)). Dateien löscht
  Cowork nie ohne Rückfrage ([Doku](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely)).
- **Gedächtnis:** Organization settings › Capabilities schaltet es für alle an oder aus; Standard: an. Danach entscheidet
  jede Person für sich; ist es für alle aus, kann keine Person es für sich einschalten. Der Owner sieht die Erinnerungen
  einzelner Personen nicht. Je Projekt lässt sich „Use account memory“ ausschalten. Legt eure Regel fest und tragt sie in
  die Anweisungen des Agenten ein
  ([Doku](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)).
- **Eigene Skills der Personen:** Organization settings › Plugins & skills › Policy › „User-created skills“. Aus, wenn nur
  geprüfte Skills laufen sollen ([Doku](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization)).
- **Bewerten (Daumen):** Organization settings › Data and Privacy › „Rate chats“ aus, siehe Datenschutz
  ([Doku](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training)).
- **Datenschutz:** Keine Rechtsberatung; lasst das Ergebnis von euren Datenschutz-Fachleuten bestätigen.
  - **Training:** In Team und Enterprise trainiert Anthropic standardmäßig nicht mit euren Eingaben und Ergebnissen.
    Ausnahme: Wer mit dem Daumen bewertet, gibt diesen Chat zum Training frei; er wird bis zu fünf Jahre gespeichert. Der
    Owner schaltet das mit „Rate chats“ ab ([Doku](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training)).
  - **Vertrag:** Der DPA mit Standardvertragsklauseln ist Teil der Commercial Terms; wer sie annimmt, nimmt ihn an
    ([Doku](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa)).
  - **Datenort:** Die Daten liegen in den USA. Verarbeitet werden Anfragen standardmäßig in ausgewählten Ländern in den
    USA, Europa, Asien und Australien. Eine Einstellung „nur USA“ gibt es nur in Enterprise mit Abrechnung nach Verbrauch;
    einen Datenort EU für Team oder Enterprise nennt die Doku nicht
    ([Doku](https://privacy.claude.com/en/articles/7996890-where-are-your-servers-located-do-you-host-your-models-on-eu-servers)).
  - **EU nur über einen Cloud-Anbieter:** Über Amazon Bedrock (Profil „EU“) oder Google Cloud (Endpunkt „eu“) bleiben
    Anfragen in der EU ([Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock),
    [Google Cloud](https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/google-managed)). In
    der Claude-App geht das nur mit Claude Desktop über einen Cloud-Anbieter. Dann fehlt viel von oben: Projekte liegen auf
    dem eigenen Rechner und lassen sich nicht teilen, geplante Aufgaben laufen nur bei wachem Rechner, und eine Anweisung
    für alle beschreibt die Doku dort nicht
    ([Doku](https://support.claude.com/en/articles/18426225-move-from-claude-enterprise-to-claude-desktop-on-a-cloud-provider)).

## Automatisierungen

- **Geplante Aufgabe:** Seitenleiste „Scheduled“ oder `/schedule` in einer Cowork-Aufgabe; Name, Prompt, Takt (stündlich,
  täglich, wöchentlich, werktags, von Hand), Freigabe-Modus. Den Auftrag legst du als Skill an oder als Anweisung eines
  Cowork-Projekts, an das die Aufgabe gebunden ist. Mehr zum Baustein: [Automatisierungen](../docs/automatisierungen.md)
  ([Geplante Aufgaben](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork),
  [Projekte](https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork)).
- **Wie sie läuft:** in der Cloud, auch wenn der Rechner aus ist, und mit Connectors und Skills. Jeder Lauf ist eine eigene
  Sitzung, die du danach nachlesen kannst.
- **Schreiben:** Schreibende Werkzeuge fragen in Cowork je Aufgabe, solange „Allow ‚Always allow‘ for connector tools“
  (Organization settings › Cowork › Permissions) aus ist; Standard: aus. Soll eine geplante Aufgabe ins Feedback-Log
  schreiben, braucht das Anlegen „Always allow“ und diese Cowork-Einstellung
  ([Cowork im Team](https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans)).
- **Freigabe:** Laut Doku können geplante Aufgaben den Zugriff auf Werkzeuge mit „Needs approval“ verlieren. Ob der Lauf
  dann anhält oder ohne das Werkzeug weiterläuft: [OFFEN: in der Doku nicht beschrieben, mit einem harmlosen Testlauf
  prüfen] ([Zugriff verlieren](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide)).

## Setup mit dem Start-Prompt

Entpack die ZIP dieses Repositorys und lade in einem **normalen Chat** (nicht im gemeinsamen Projekt) die vier Dateien aus dem Ordner
`anleitung` und diese Seite hoch. Dann füg den [Start-Prompt](../START-PROMPT.md) ein. Hochladen: im Chat unten links „+“ › „Add files or photos“ › Dateien wählen ›
„Open“, oder per Ziehen in den Chat.

- **ZIP:** Die Liste der Dateitypen nennt PDF, DOCX, CSV, TXT, HTML, ODT, RTF, EPUB, JSON und XLSX, ZIP nicht.
  [OFFEN: ob der Chat ZIP-Dateien annimmt; sonst entpacken und die Dateien einzeln hochladen, höchstens 20 Dateien je
  Chat] ([Hochladen](https://support.claude.com/en/articles/8241126-upload-files-to-claude)). Auch `.md` steht nicht in der
  Liste. [OFFEN: ob der Chat `.md`-Dateien annimmt; sonst den Text der Datei in den Chat kopieren]
- **Hilfe-Seiten nachschlagen:** Claude kann im Web suchen, wenn der Owner die Websuche unter Organization settings ›
  Capabilities eingeschaltet hat. Im Chat schaltest du sie über „+“ › „Web search“ ein; in der neuen Claude-Ansicht gibt
  es keinen Schalter, dort sucht Claude, wenn es hilft
  ([Websuche](https://support.claude.com/en/articles/10684626-enable-and-use-web-search)).
