# Claude

Stand: 17.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link.

**Kurz:** Claude hat eine eingebaute Skill-Funktion, Connectors mit Rechten je Werkzeug, die der Owner für alle festlegt,
und geplante Aufgaben, die in der Cloud laufen. Der Agent ist ein gemeinsames Projekt mit Projektanweisung und
Projektwissen. Schwierig ist die Anweisung für alle: Sie hat höchstens 3.000 Zeichen, und Mitglieder sehen sie nicht. Eure
Daten liegen in den USA, und geplante Läufe kommen an Werkzeuge, die vorher fragen sollen, unter Umständen nicht heran.

**Tarif:** Team oder Enterprise. Nur dort gibt es die Anweisung für alle und die zentralen Schalter für Connectors, Skills
und Gedächtnis ([Doku](https://support.claude.com/en/articles/14546867-set-organization-instructions)). Beide fallen unter
die Commercial Terms, in die der Vertrag zur Auftragsverarbeitung (DPA) automatisch eingebunden ist
([Doku](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa)).

## Agent

- **Anlegen:** ein gemeinsames Projekt, beim Anlegen „Public“, dann nutzt es die ganze Organisation. Die
  [Anweisungen des Agenten](../1-agent/anweisungen-des-agenten.md) kommen in die Projektanweisung (im Projekt „Set project
  instructions“); sie gilt in allen Chats des Projekts. Zeichengrenze der Projektanweisung: [OFFEN: in der Doku nicht
  genannt]. Das [Profil](../1-agent/abteilungsprofil.md) und das
  [Governance-Handbuch](../4-governance/governance-handbuch.md) legst du als Dateien ins Projektwissen (rechts im Projekt
  „+“) ([Projekte](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)).
- **Teilen:** Das Projekt wirkt nur in Chats dieses Projekts. Ändern darf nur, wer „Can edit“ hat; alle anderen bekommen
  „Can view“ ([Teilen](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)).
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
- **Feedback-Log:** Das [Feedback-Log](../2-skills/feedback-log.csv) ist eine Tabelle in einem Tool, das über einen
  Connector verbunden ist. Unter Tool permissions: Eintrag anlegen „Always allow“, ändern und löschen „Blocked“. Ob der
  Connector Anlegen und Löschen als getrennte Werkzeuge anbietet: [OFFEN: je Connector prüfen]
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
- **Größe:** Wird das Wissen zu groß, schaltet Claude auf Suche um und liest dann nicht mehr jede Datei ganz. Dateitypen
  und Größe: [OFFEN: in der Doku nicht genannt].
- **kontext-index:** als Datei ins Projektwissen; den Index zusätzlich in die Projektanweisung, die in allen Chats des
  Projekts gilt. [OFFEN: ob der Agent Dateien im Projektwissen ändern kann; sonst kontext-index und kontext-log über einen
  Connector anbinden wie das Feedback-Log]

## Governance

Alles stellt der **Owner** (oder Primary Owner) ein. Die Person selbst kann nur enger stellen, nie weiter.

- **Ampel als Text:** kurz in die Anweisung für alle und vollständig im
  [Governance-Handbuch](../4-governance/governance-handbuch.md) im Projektwissen, weil Mitglieder die Anweisung für alle
  nicht sehen ([Doku](https://support.claude.com/en/articles/14546867-set-organization-instructions)).
- **Rot und Gelb als Sperre:** Customize › Connectors › Connector wählen › Tool permissions. Je Werkzeug „Always allow“,
  „Needs approval“ oder „Blocked“; das gilt für alle, keine Person kann es übersteuern. Rot = „Blocked“: jedes Werkzeug,
  das sendet, antwortet, weiterleitet, löscht, teilt, einlädt, veröffentlicht oder bezahlt. Gelb = „Needs approval“:
  Termin anlegen oder bestehende Daten ändern. Was blockiert ist, sieht die Person ausgegraut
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
  Cowork-Projekts, an das die Aufgabe gebunden ist. Mehr zum Baustein: [Automatisierungen](../5-automatisierungen/README.md)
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

Lade das ZIP dieses Repositorys in einem **normalen Chat** hoch (nicht im gemeinsamen Projekt) und füg den
[Start-Prompt](../START-PROMPT.md) ein. [OFFEN: ob der Chat ZIP-Dateien annimmt; sonst entpacken und die Dateien einzeln
hochladen]
