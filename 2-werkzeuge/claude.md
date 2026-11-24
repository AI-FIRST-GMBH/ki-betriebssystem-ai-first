# Claude
Stand: 17.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link.

**Tarif:** Team oder Enterprise. Nur dort gibt es die Anweisung für alle und die zentralen Schalter für Connectors, Skills
und Gedächtnis ([Doku](https://support.claude.com/en/articles/14546867-set-organization-instructions)). Beide fallen unter
die Commercial Terms, in die der Vertrag zur Auftragsverarbeitung (DPA) automatisch eingebunden ist
([Doku](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa)).

**Was gut ist und was schwierig:** Claude hat eine eingebaute Skill-Funktion, Connectors mit Rechten je Werkzeug, die der
Owner für alle festlegt, und geplante Aufgaben, die in der Cloud laufen. Schwierig ist die Anweisung für alle: Sie hat
höchstens 3.000 Zeichen, und Mitglieder sehen sie nicht. Eure Daten liegen in den USA, und geplante Läufe kommen an
Werkzeuge, die vorher fragen sollen, unter Umständen nicht heran.

## Wo kommt was hin?
| Was | Wohin in Claude (Klickpfad) | Grenzen | Beleg |
| --- | --- | --- | --- |
| Kern-Anweisung (`4-vorlagen/AGENTS.md`) | Organization settings › Organization and access › Organization instructions › „Save changes“ | Höchstens 3.000 Zeichen. Nur Owner und Primary Owner setzen und sehen sie, Mitglieder nicht. Änderungen brauchen bis zu einer Stunde. Was nicht hineinpasst, kommt als Skill für alle und ins Projektwissen. | [Doku](https://support.claude.com/en/articles/14546867-set-organization-instructions) |
| Persönliche Anweisung (`4-vorlagen/persoenliche-anweisung.md`) | Jede Person selbst: Initialen unten links › Settings › Your Claude (ältere Ansicht: Account) › Instructions | Widerspricht sie der Anweisung für alle, gilt die Anweisung für alle. Gedächtnis: Der Owner schaltet es für alle an oder aus (Organization settings › Capabilities), danach entscheidet jede Person für sich. Zeichengrenze: [OFFEN: in der Doku nicht genannt] | [Doku](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features), [Gedächtnis](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context), [Vorrang](https://support.claude.com/en/articles/14546867-set-organization-instructions) |
| Wissensbasis (`4-vorlagen/kontext/`) | Ein gemeinsames Projekt (beim Anlegen „Public“, dann nutzt es die ganze Organisation), rechts im Projekt „+“ beim Projektwissen, eine Datei je Thema | Wirkt nur in Chats dieses Projekts. Ändern darf nur, wer „Can edit“ hat. Wird das Wissen zu groß, schaltet Claude auf Suche um und liest dann nicht mehr jede Datei ganz. Dateitypen und Größe: [OFFEN: in der Doku nicht genannt] | [Doku](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects), [Teilen](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing) |
| Index (`4-vorlagen/kontext/index.md`) | Als Datei ins Projektwissen; den Haupt-Index zusätzlich in die Projektanweisung (im Projekt „Set project instructions“) | Die Projektanweisung gilt in allen Chats des Projekts. Zeichengrenze der Projektanweisung: [OFFEN: in der Doku nicht genannt] | [Doku](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) |
| Landkarte (`4-vorlagen/kontext/landkarte.md`) | Als Datei ins Projektwissen; in der Kern-Anweisung nur der Verweis darauf | „Can edit“ nur für die Rolle, die die Landkarte freigibt. Alle anderen bekommen „Can view“. | [Doku](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing) |
| Skills (`3-skills/<name>/SKILL.md`) | Owner: Organization settings › Plugins & skills › Add › Upload a skill (ZIP mit `SKILL.md`) | Vorher unter Plugins & skills › Policy „Cloud code execution and file creation“ und „Skills“ einschalten, ohne Code-Ausführung laufen keine Skills. Bereitgestellte Skills gelten sofort für alle. Eine Person kann sie unter Customize › Skills für sich ausschalten, aber nicht löschen. | [Doku](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization), [Nutzung](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Prüffälle (`3-skills/_pruef-faelle/`) | In ein eigenes Projekt nur für die KI-Verantwortliche, nicht ins gemeinsame Projekt. Test in einem neuen Chat außerhalb dieses Projekts, vor der ersten Nachricht im Menü „+“ „Memory“ ausschalten | Kein Inkognito-Chat zum Testen: Dort kann Claude keinen Code ausführen, also laufen keine Skills. Wissen wandert zwischen Chats nur über das Projektwissen. | [Inkognito und Memory](https://support.claude.com/en/articles/12260368-use-incognito-chats), [Projekte](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) |
| Prüfer (`3-skills/pruefer/`) | Als Skill „pruefer“ bereitstellen wie oben; je Prüfung ein neuer Chat mit „Memory“ aus, nur mit Ergebnis und Kriterien | Der neue Chat kennt den Verlauf des alten nicht. Ob Claude im Chat einen Prüfer selbst als zweiten Agenten starten kann: [OFFEN: in der Doku für Claude nicht beschrieben] | [Skills](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization), [Memory aus](https://support.claude.com/en/articles/12260368-use-incognito-chats) |
| Ampel und Regeln (`4-vorlagen/regeln/`) | Ampel kurz in die Kern-Anweisung und vollständig als Datei ins Projektwissen (weil Mitglieder die Kern-Anweisung nicht sehen). Rot und Gelb zusätzlich als Sperre: Customize › Connectors › Connector wählen › Tool permissions | Je Werkzeug „Always allow“, „Needs approval“ oder „Blocked“, gilt für alle, keine Person kann es übersteuern. Rot = „Blocked“, Gelb = „Needs approval“. Die Einstellung kann nur einschränken, was das Quellsystem der Person ohnehin erlaubt. | [Kern-Anweisung](https://support.claude.com/en/articles/14546867-set-organization-instructions), [Connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities) |
| Automatisierungen (`4-vorlagen/automatisierungen/auftrag-vorlage.md`) | Geplante Aufgabe: Seitenleiste „Scheduled“ oder `/schedule` in einer Cowork-Aufgabe; Name, Prompt, Takt (stündlich, täglich, wöchentlich, werktags, von Hand), Freigabe-Modus. Den Auftrag als Skill oder als Anweisung eines Cowork-Projekts, an das die Aufgabe gebunden ist | Läuft in der Cloud, auch wenn der Rechner aus ist, und nutzt Connectors und Skills. Schreibende Werkzeuge fragen in Cowork je Aufgabe, solange „Allow ‚Always allow‘ for connector tools“ (Organization settings › Cowork › Permissions) aus ist; Standard: aus. Laut Doku können geplante Aufgaben den Zugriff auf Werkzeuge mit „Needs approval“ verlieren. Ob der Lauf dann anhält oder ohne das Werkzeug weiterläuft: [OFFEN: in der Doku nicht beschrieben, mit einem harmlosen Testlauf prüfen] | [Geplante Aufgaben](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork), [Cowork im Team](https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans), [Zugriff verlieren](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide), [Projekte](https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork) |
| Logbuch (`4-vorlagen/lernschleife/logbuch.md`) | Liste oder Tabelle in einem Tool, das über einen Connector verbunden ist. Unter Tool permissions: Eintrag anlegen „Always allow“, ändern und löschen „Blocked“ | Soll eine geplante Aufgabe ins Logbuch schreiben, braucht das Anlegen „Always allow“ und die Cowork-Einstellung oben. Ob der Connector Anlegen und Löschen als getrennte Werkzeuge anbietet: [OFFEN: je Connector prüfen] | [Connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities), [Cowork im Team](https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans) |
| OS-Check (`4-vorlagen/lernschleife/os-check.md`) | Den OS-Check als Skill bereitstellen wie oben und eine geplante Aufgabe „wöchentlich“ dazu | Wie bei Automatisierungen. Jeder Lauf ist eine eigene Sitzung, die du danach nachlesen kannst. | [Skills](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization), [Geplante Aufgaben](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) |

## Was du abschalten musst
Alles stellt der **Owner** (oder Primary Owner) ein. Die Person selbst kann nur enger stellen, nie weiter.
- **Connectors freigeben:** Organization settings › Connectors › „Browse connectors“ › „Add to your team“. Gib nur Connectors
  frei, die in der Landkarte stehen. Jede Person meldet sich danach selbst an
  ([Doku](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).
- **Senden, löschen, teilen:** Customize › Connectors › Connector wählen › Tool permissions. Jedes Werkzeug, das sendet,
  antwortet, weiterleitet, löscht, teilt, einlädt, veröffentlicht oder bezahlt, auf „Blocked“. Termin anlegen oder bestehende
  Daten ändern auf „Needs approval“. Was blockiert ist, sieht die Person ausgegraut
  ([Doku](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).
- **Cowork:** „Allow ‚Always allow‘ for connector tools“ unter Organization settings › Cowork › Permissions bleibt aus, bis eine
  Automatisierung das Freischalt-Gate bestanden hat. Ist es aus, fragt Claude bei schreibenden Werkzeugen je Aufgabe
  ([Doku](https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans)). Dateien löscht
  Cowork nie ohne Rückfrage ([Doku](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely)).
- **Gedächtnis:** Organization settings › Capabilities schaltet es für alle an oder aus; Standard: an. Ist es für alle aus,
  kann keine Person es für sich einschalten. Der Owner sieht die Erinnerungen einzelner Personen nicht. Je Projekt lässt sich
  „Use account memory“ ausschalten. Legt die Teamregel aus Schritt 1 fest und tragt sie in die Kern-Anweisung ein
  ([Doku](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)).
- **Eigene Skills der Personen:** Organization settings › Plugins & skills › Policy › „User-created skills“. Aus, wenn nur
  geprüfte Skills laufen sollen ([Doku](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization)).
- **Bewerten (Daumen):** Organization settings › Data and Privacy › „Rate chats“ aus, siehe unten
  ([Doku](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training)).

## Datenschutz und Datenort
Keine Rechtsberatung. Lasst das Ergebnis im [Anbieter-Check](../4-vorlagen/regeln/anbieter-check.md) von euren
Datenschutz-Fachleuten bestätigen.
- **Training:** In Team und Enterprise trainiert Anthropic standardmäßig nicht mit euren Eingaben und Ergebnissen. Ausnahme:
  Wer mit dem Daumen bewertet, gibt diesen Chat zum Training frei; er wird bis zu fünf Jahre gespeichert. Der Owner schaltet
  das mit „Rate chats“ ab ([Doku](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training)).
- **Vertrag:** Der DPA mit Standardvertragsklauseln ist Teil der Commercial Terms; wer sie annimmt, nimmt ihn an
  ([Doku](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa)).
- **Datenort:** Die Daten liegen in den USA. Verarbeitet werden Anfragen standardmäßig in ausgewählten Ländern in den USA,
  Europa, Asien und Australien. Eine Einstellung „nur USA“ gibt es nur in Enterprise mit Abrechnung nach Verbrauch; einen
  Datenort EU für Team oder Enterprise nennt die Doku nicht
  ([Doku](https://privacy.claude.com/en/articles/7996890-where-are-your-servers-located-do-you-host-your-models-on-eu-servers)).
- **EU nur über einen Cloud-Anbieter:** Über Amazon Bedrock (Profil „EU“) oder Google Cloud (Endpunkt „eu“) bleiben Anfragen
  in der EU ([Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock),
  [Google Cloud](https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/google-managed)). In
  der Claude-App geht das nur mit Claude Desktop über einen Cloud-Anbieter. Dann fehlt viel von oben: Projekte liegen auf dem
  eigenen Rechner und lassen sich nicht teilen, geplante Aufgaben laufen nur bei wachem Rechner, und eine Anweisung für alle
  beschreibt die Doku dort nicht ([Doku](https://support.claude.com/en/articles/18426225-move-from-claude-enterprise-to-claude-desktop-on-a-cloud-provider)).

## Einrichtungs-Skill bereitstellen
1. Lade die Datei `SKILL.md` aus dem Hauptordner des Repositorys als Skill hoch, so wie es oben in der Zeile „Skills“
   steht (als ZIP: die `SKILL.md` allein in einem Ordner).
2. Leg den Ordner `1-konzept/`, diese Seite, den Ordner `4-vorlagen/` und die Skills aus `3-skills/` dorthin, wo der Agent
   Dateien liest (Zeile „Wissensbasis“ oben). Den Unterordner `3-skills/_pruef-faelle/` lässt du weg, sonst liest der
   Agent beim Testen die erwarteten Antworten mit. Für die Einrichtung reicht das; die Vorlagen verschiebst du danach an ihren Platz.
3. Sag dem Agenten: „Richte unser KI-Betriebssystem ein.“
[OFFEN: ob der Agent zusätzliche Dateien im ZIP des Skills liest; dann könnten die Vorlagen direkt mit in den Skill]

## So erkennt der Einrichtungs-Skill dieses Tool
- **Woran du merkst, dass du in Claude läufst:** Die Claude-App gibt dir zu Beginn jedes Gesprächs eine Systemanweisung mit,
  die dich als Claude von Anthropic ausweist ([Doku](https://platform.claude.com/docs/en/release-notes/system-prompts)). Kannst
  du geplante Aufgaben anlegen oder Dateien im Ordner der Person bearbeiten, läufst du in Cowork oder in der neuen
  gemeinsamen Ansicht von Chat und Cowork ([Doku](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)).
- **Welche Integrationen du hast:** Nenn die Werkzeuge aus deiner eigenen Werkzeugliste. Jeder verbundene Connector bringt
  dort seine Werkzeuge mit, meist mit dem Namen des Tools darin. Ordne sie nach Mail, Kalender, Ablage, Chat, CRM und
  Sonstiges, je mit „lesen“, „schreiben“, „senden“. Fehlt ein Werkzeug, das du erwartest, hat der Owner es vielleicht gesperrt. Welche
  Skills du hast, steht ebenfalls in deinem Kontext.
- **Wo die Person nachschaut:** Customize › Connectors oder im Chat „+“ › Connectors › „Manage connectors“; Skills unter
  Customize › Skills ([Connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities),
  [Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)). Der Owner sieht zusätzlich Organization
  settings › Connectors.

## Ausbau-Weg mit Claude Code
Claude Code arbeitet direkt mit den Dateien eines Repositorys. Es liest eine `AGENTS.md` als Projektanweisung, wenn im Ordner
keine `CLAUDE.md` liegt, oder über die Zeile `@AGENTS.md` in einer `CLAUDE.md`
([Doku](https://code.claude.com/docs/en/memory)). Wie der ganze Aufbau im Repository aussieht: [repository.md](repository.md).
