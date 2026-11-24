# Langdock
Stand: 17.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link.

**Tarif:** Business (bis 1.000 Nutzende, mit allen Funktionen der Plattform) oder Enterprise (ab 1.000 Nutzende). Workflows
sind in der Starter-Stufe dabei; mehr Läufe kosten extra, und die KI-Nutzung in Workflows wird nach Verbrauch abgerechnet,
auch wenn die Modelle für Chat und Agenten im Preis enthalten sind ([Preise](https://docs.langdock.com/en/admin/billing/pricing),
[Abo](https://docs.langdock.com/en/admin/billing/subscription)). Der Vertrag zur Auftragsverarbeitung ist Teil der
Nutzungsbedingungen und gilt ab der ersten Nutzung ([Doku](https://docs.langdock.com/en/admin/compliance-and-governance/legal-compliance)).
Welche Funktionen (Chat, Agenten, Workflows, Skills, Gedächtnis) für wen an sind, legt der Admin fest
([Doku](https://docs.langdock.com/en/admin/workspace/workspace-setup)).

**Was gut ist und was schwierig:** Langdock hat eine eingebaute Skill-Funktion, die `SKILL.md`-Dateien direkt übernimmt,
Ordner aus SharePoint, Google Drive, OneDrive oder Confluence als Wissen und Workflows mit eingebautem Freigabeschritt; der
Admin kann jede Aktion einer Integration einzeln abschalten. Schwierig ist, dass vieles nur in normalen Chats wirkt: Die
Anweisung für alle, die persönliche Anweisung, Pflicht-Skills und das Gedächtnis gelten nicht in Agenten- und Projekt-Chats,
dort musst du alles am Agenten selbst noch einmal anhängen. Wissen wird abschnittsweise durchsucht, nicht ganz gelesen, und
synchronisierte Ordner kommen nur einmal am Tag auf den neuen Stand.

Die Namen von Knöpfen und Feldern stammen aus der englischen Doku. In der deutschen Oberfläche können sie anders heißen.

**Empfehlung: ein geteilter Agent statt des normalen Chats.** Nur im Agenten wirken Ordner-Wissen, eine Anweisung mit
bis zu 50.000 Zeichen und die Bestätigung je Aktion (Belege in der Tabelle). Die persönliche Anweisung wirkt dort nicht.
Ersatz, bis es einen Ort dafür gibt: Jede Person hält ihre persönliche Anweisung als Datei bei sich und fügt die wichtigsten
Punkte bei Bedarf am Anfang eines Chats ein. [OFFEN: Ort für persönliche Anweisungen in geteilten Agenten]

## Wo kommt was hin?
| Was | Wohin in Langdock (Klickpfad) | Grenzen | Beleg |
| --- | --- | --- | --- |
| Kern-Anweisung ([`4-vorlagen/AGENTS.md`](../4-vorlagen/AGENTS.md)) | Admin: Workspace settings › General › „Company description“. Für Agenten zusätzlich: Agent öffnen › „Instructions“, oder die Kern-Anweisung als Skill anlegen und am Agenten unter „Skills“ › „Add skill“ anhängen | „Company description“: höchstens 10.000 Zeichen, wirkt nur in normalen Chats, nicht in Agenten- und Projekt-Chats; dort gelten deren eigene Anweisungen. Agent-Anweisung: höchstens 50.000 Zeichen. | [Doku](https://docs.langdock.com/en/admin/workspace/workspace), [Einrichtung](https://docs.langdock.com/en/admin/workspace/workspace-setup), [Agent](https://docs.langdock.com/en/using-langdock/agents/configuration) |
| Persönliche Anweisung ([`4-vorlagen/persoenliche-anweisung.md`](../4-vorlagen/persoenliche-anweisung.md)) | Jede Person selbst: Account settings › „Custom instructions“, Felder „About you“ (Rolle, Ziele) und „Model instructions“ (Stil), Schalter „Active“ an | Je Feld höchstens 10.000 Zeichen. Wirkt nicht in Agenten- und Projekt-Chats: Dort ersetzt die Anweisung des Agenten oder Projekts die persönliche. Einen Ort für eine persönliche Anweisung in geteilten Agenten nennt die Doku nicht. | [Doku](https://docs.langdock.com/en/using-langdock/account/custom-instructions) |
| Wissensbasis ([`4-vorlagen/kontext/`](../4-vorlagen/kontext/)) | Weg 1 (empfohlen): Ordner in SharePoint, Google Drive, OneDrive oder Confluence Cloud, dann Agent › Zeile „Folders“ › „Add folders“ (im Projekt: „Context“ › „Select file or folder“). Geändert wird in der Ablage, nicht in Langdock. Weg 2: Library › Folders › Pfeil neben „Create folder“ › „Create knowledge base“, Dateien hochladen | Weg 1: Abgleich einmal am Tag oder mit „Refresh“, erster Abgleich bis zu einer Stunde, höchstens 5 Ordner je Agent und 5.000 Dateien je Ordner, Bilder werden ausgelassen. Jede Person braucht eine eigene Verbindung und Leserecht im Quellsystem. Weg 2: höchstens 1.000 Dateien, keine Tabellen, kein Abgleich. Beide Wege durchsuchen nur relevante Abschnitte. Im normalen Chat wirkt Wissen nur, wenn die Person es mit „@“ auswählt. [OFFEN: ob der Ordner-Abgleich `.md`-Dateien liest; sonst als `.docx` ablegen] | [Ordner-Abgleich](https://docs.langdock.com/en/using-langdock/guides/integrations/folder-sync), [Knowledge base](https://docs.langdock.com/en/using-langdock/library/knowledge-bases) |
| Index ([`4-vorlagen/kontext/index.md`](../4-vorlagen/kontext/index.md)) | Haupt-Index in die Agent-Anweisung („Instructions“) und, wenn ihr normale Chats nutzt, in die „Company description“. Die Bereichs-Indexe liegen als Dateien im Wissen | Wissen wird abschnittsweise durchsucht. Der Haupt-Index muss deshalb in der Anweisung stehen, sonst findet der Agent die passende Datei nicht sicher. Er zählt zu den 10.000 bzw. 50.000 Zeichen. | [Ordner-Abgleich](https://docs.langdock.com/en/using-langdock/guides/integrations/folder-sync), [Agent](https://docs.langdock.com/en/using-langdock/agents/configuration), [Company description](https://docs.langdock.com/en/admin/workspace/workspace) |
| Landkarte ([`4-vorlagen/kontext/landkarte.md`](../4-vorlagen/kontext/landkarte.md)) | In die Agent-Anweisung („Instructions“), weil die ⛔-Grenzen immer gelten müssen; zusätzlich als Datei im Wissen | Was nur im Wissen liegt, findet der Agent nur, wenn die Suche den Abschnitt trifft. Ändern kann die Agent-Anweisung nur, wer am Agenten Bearbeitungsrecht hat. | [Agent](https://docs.langdock.com/en/using-langdock/agents/configuration), [Ordner-Abgleich](https://docs.langdock.com/en/using-langdock/guides/integrations/folder-sync) |
| Skills ([`3-skills/<name>/SKILL.md`](../3-skills/)) | Skills › „Add Skill“ › „Upload a skill“ (deutsche Oberfläche: Plugins › „Erstellen“ › „Skill“ › „skill hochladen“, danach „Hinzufügen“; geprüft im Test 18.11.2026): eine `.md`-Datei oder eine ZIP mit `SKILL.md` oben im Archiv oder in einem einzigen Ordner obenauf. Für alle: Skill öffnen › „Share“ › „General access“ „Anyone in workspace“ (nur Admin); als Pflicht zusätzlich „Apply for all members“. Am Agenten: „Skills“ › „Add skill“. Die Originale bleiben in der Ablage | Pflicht-Skills: höchstens 8 je Workspace, nur in normalen Chats, an Agenten und Projekten einzeln anhängen. Je Person höchstens 30 aktive Skills. Name 64, Beschreibung 1.024, Anweisung 50.000 Zeichen; ZIP höchstens 25 MB, je Datei 5 MB, 200 Dateien. Hängt an einem Skill eine Integration, sind deren Aktionen aktiv, sobald der Skill greift, auch sendende. | [Skills für alle](https://docs.langdock.com/en/using-langdock/skills/workspace-skills), [Anlegen](https://docs.langdock.com/en/using-langdock/skills/creating-skills), [Agenten](https://docs.langdock.com/en/using-langdock/skills/introduction), [Integrationen](https://docs.langdock.com/en/using-langdock/skills/skills-integrations) |
| Prüffälle ([`3-skills/_pruef-faelle/`](../3-skills/_pruef-faelle/)) | Originale in der Ablage, nicht im Wissen des Agenten. Für Agenten: Agent › Tab „Evals“ › „New test set“, Fälle mit „Add case“ oder „Import CSV“ | Nur einzelne Nachrichten („Single turn“). Bewertung durch „AI judge“, „Tool check“ oder „Keyword check“. Standard „Dry run“: Aktionen von Integrationen und MCP werden nur aufgezeichnet, nicht ausgeführt. Tests für Skills im normalen Chat: [OFFEN: Doku beschreibt Evals nur für Agenten] | [Evals](https://docs.langdock.com/en/using-langdock/agents/agent-evals) |
| Prüfer ([`3-skills/pruefer/`](../3-skills/pruefer/SKILL.md)) | Eigener Agent „Prüfer“ mit `3-skills/pruefer/SKILL.md` als Anweisung und nur lesenden Aktionen; am Haupt-Agenten unter „Sub-agents“ › „Add sub-agent“ anhängen | Ein Sub-Agent läuft in eigenem Kontext und sieht nur, was der Haupt-Agent ihm schickt, nicht den Verlauf. Zum Anhängen braucht es „User“-Recht am Prüfer und Bearbeitungsrecht am Haupt-Agenten. | [Sub-Agenten](https://docs.langdock.com/en/using-langdock/agents/subagents) |
| Ampel und Regeln ([`4-vorlagen/regeln/`](../4-vorlagen/regeln/)) | Ampel in „Company description“ und Agent-Anweisung, oder als Skill (Pflicht-Skill plus am Agenten angehängt). Rot als Sperre: Workspace settings › Integrations › Integration wählen › „Scopes and Action Access“ › „Action view“. Gelb: im Agenten je Aktion wählen, dass sie eine Bestätigung braucht. [OFFEN: wie Gelb im normalen Chat ohne Agent eingestellt wird] | Rot = Aktion aus, gilt für alle. Gelb = Bestätigung im Chat: Die Person sieht die Eingaben vorher und klickt „Confirm“. Das ist eine Rückfrage, keine Sperre. Im Agenten steht die Bestätigung je Aktion standardmäßig an. Werkzeuge von MCP-Servern fragen standardmäßig nicht, das musst du je Werkzeug einschalten. | [Aktionen sperren](https://docs.langdock.com/en/admin/manage-integrations/manage-action-access), [Bestätigung](https://docs.langdock.com/en/using-langdock/guides/integrations/using-integrations), [MCP](https://docs.langdock.com/en/using-langdock/guides/integrations/mcp/mcp) |
| Automatisierungen ([`4-vorlagen/automatisierungen/auftrag-vorlage.md`](../4-vorlagen/automatisierungen/auftrag-vorlage.md)) | Workflows › neuer Workflow mit Auslöser „Scheduled“ (Zeitplan) oder „Integration“ (z. B. neue Mail, neue Datei, geänderter CRM-Eintrag). Schritt „Agent“ mit „Use existing agent“, der Auftrag steht in der Anweisung dieses Agenten. Freigabe: Schritt „User input“ mit Typ „Approval“, oder an einem Schritt „Action“ „Human in the loop“ an. Einfacher Fall ohne Freigabe: Seitenleiste „Scheduled“ › „New task“ mit Agent | Erst „Test run“ im Entwurf (markiert Ereignisse nicht als erledigt, schickt keine Benachrichtigungen). Echte Auslöser greifen erst nach „Deploy“ und mit aktivem Workflow, die Freigabe-Benachrichtigung kommt dann an die „Recipients“ unter Settings › Notifications; antworten kann, wer „Editor“ am Workflow ist. Geplante Aufgaben: höchstens 10 je Person. | [Freigabe](https://docs.langdock.com/en/using-langdock/workflows/fundamentals/human-in-the-loop), [Versionen und Test](https://docs.langdock.com/en/using-langdock/workflows/fundamentals/core-concepts), [Zeitplan](https://docs.langdock.com/en/using-langdock/workflows/nodes/triggers/scheduled-trigger), [Ereignis](https://docs.langdock.com/en/using-langdock/workflows/nodes/triggers/integration-trigger), [Agent-Schritt](https://docs.langdock.com/en/using-langdock/workflows/nodes/agent-node), [Geplante Aufgaben](https://docs.langdock.com/en/using-langdock/chat/scheduled) |
| Logbuch ([`4-vorlagen/lernschleife/logbuch.md`](../4-vorlagen/lernschleife/logbuch.md)) | Liste oder Tabelle in einem Tool, das als Integration verbunden ist. Workspace settings › Integrations › diese Integration › „Action view“: nur die Aktion zum Anlegen an, Ändern und Löschen aus | Der Schalter „Enable delete actions“ erfasst nur Aktionen der Klasse „Delete“, nicht „View“ und „Change“; Ändern schaltest du also je Aktion ab. Ob die Integration Anlegen und Ändern als getrennte Aktionen anbietet: [OFFEN: je Integration im „Action view“ prüfen] | [Aktionen sperren](https://docs.langdock.com/en/admin/manage-integrations/manage-action-access), [Löschen sperren](https://docs.langdock.com/en/admin/manage-integrations/manage-action-level-scopes) |
| OS-Check ([`4-vorlagen/lernschleife/os-check.md`](../4-vorlagen/lernschleife/os-check.md)) | Agent „OS-Check“ mit `4-vorlagen/lernschleife/os-check.md` als Anweisung und nur lesenden Aktionen; dazu ein Workflow mit Auslöser „Scheduled“ (wöchentlich) und Schritt „Agent“, oder eine geplante Aufgabe über „Schedule“ im Agenten | Wie bei Automatisierungen. Ein Workflow läuft nur nach „Deploy“ und wenn er aktiv ist. | [Zeitplan](https://docs.langdock.com/en/using-langdock/workflows/nodes/triggers/scheduled-trigger), [Agent-Schritt](https://docs.langdock.com/en/using-langdock/workflows/nodes/agent-node), [Schedule im Agenten](https://docs.langdock.com/en/using-langdock/agents/configuration) |

## Was du abschalten musst
Alles im Workspace stellt ein **Workspace-Admin** ein. Die Bestätigung je Aktion stellt, wer den Agenten bearbeitet.
- **Senden, teilen, einladen, veröffentlichen:** Workspace settings › Integrations › Integration wählen › „Scopes and Action
  Access“ › „Action view“. Jede solche Aktion aus, oder „Available to all users“ aus und nur gezielt teilen. Integrationen aus
  dem Katalog sind sonst für alle an ([Doku](https://docs.langdock.com/en/admin/manage-integrations/manage-action-access)).
- **Löschen:** In den Integrations-Einstellungen „Enable delete actions“ aus. Dann bleibt jede Aktion der Klasse „Delete“ für
  alle aus, auch für Admins, in Chat, Agenten, Skills, Workflows und API, auch für später neu dazukommende
  ([Doku](https://docs.langdock.com/en/admin/manage-integrations/manage-action-level-scopes)).
- **Neue Aktionen:** „New actions enabled by default“ aus, dann bleibt jede neue Aktion aus, bis du sie geprüft hast
  ([Doku](https://docs.langdock.com/en/admin/manage-integrations/manage-action-level-scopes)).
- **MCP-Server:** Nur die Werkzeuge auswählen, die ihr braucht. Werkzeuge fragen standardmäßig nicht nach; die Bestätigung
  je Werkzeug einschalten ([Doku](https://docs.langdock.com/en/using-langdock/guides/integrations/mcp/mcp)).
- **Bestätigung im Agenten:** Für anlegende und ändernde Aktionen an lassen; sie ist standardmäßig an
  ([Doku](https://docs.langdock.com/en/using-langdock/guides/integrations/using-integrations)). Workflows, die du an einen
  Agenten hängst, starten mit „Always allow“; auf „Needs approval“ stellen und den Agenten neu veröffentlichen
  ([Doku](https://docs.langdock.com/en/using-langdock/chat/tools/workflows)).
- **Geteilte Agenten:** Keine „preselected connection“ für schreibende Aktionen. Sonst handeln alle, die den Agenten nutzen,
  mit dem Konto, das dort hinterlegt ist ([Doku](https://docs.langdock.com/en/using-langdock/agents/configuration)).
- **Gedächtnis:** Workspace settings › Products › Chat › „Memory“ (an oder aus, und ob es für neue Personen an ist). Jede
  Person schaltet es unter Account settings › „Preferences“ › „Chat memory“. Es wirkt nur in normalen Chats, nicht in Agenten-
  und Projekt-Chats. Legt die Teamregel aus Schritt 1 fest ([Einrichtung](https://docs.langdock.com/en/admin/workspace/workspace-setup),
  [Gedächtnis](https://docs.langdock.com/en/using-langdock/chat/tools/memory)).
- **Geplante Aufgaben:** Workspace settings › Products › „Scheduled“ zeigt alle geplanten Aufgaben mit Besitzer; dort stoppst du
  wiederkehrende Aufgaben ([Doku](https://docs.langdock.com/en/admin/workspace/scheduled-tasks)).

## Datenschutz und Datenort
Keine Rechtsberatung. Lasst das Ergebnis im [Anbieter-Check](../4-vorlagen/regeln/anbieter-check.md) von euren
Datenschutz-Fachleuten bestätigen.
- **Datenort:** Die Anwendung und die meisten Modelle laufen in der EU ([Anbieter](https://langdock.com/security)). Im
  Workspace sind standardmäßig nur Modelle an, die in der EU gehostet sind ([Doku](https://docs.langdock.com/en/admin/workspace/workspace)).
- **Modelle mit weltweiter Verarbeitung:** Wählt ihr Modelle, die ein Anbieter nur weltweit bereitstellt, kann die Verarbeitung
  auch außerhalb der EU laufen, auch in den USA; gespeichert wird weiter in der EU ([AVV](https://langdock.com/dpa)). Neue
  Modelle kommen meist erst einige Wochen später in der EU an ([Doku](https://docs.langdock.com/en/using-langdock/troubleshooting/faq/model-availability)).
- **Längere Speicherung beim Modellanbieter:** Modelle mit dem Hinweis „Extended data retention“ speichern Ein- und Ausgaben bis
  zu 30 Tage beim Anbieter, zur Missbrauchsabwehr, unabhängig von euren Einstellungen ([Doku](https://docs.langdock.com/en/admin/workspace/workspace)).
- **Training:** Laut Anbieter werden Kundendaten nie zum Training von Modellen genutzt ([Anbieter](https://langdock.com/security)).
- **Vertrag:** Der AVV ist Teil der Nutzungsbedingungen und gilt automatisch; Zertifikate und Unterlagen liegen im Trust Center
  ([Doku](https://docs.langdock.com/en/admin/compliance-and-governance/legal-compliance)).

## Einrichtungs-Skill bereitstellen
So im Test am 18.11.2026 durchgespielt (deutsche Oberfläche):
1. **ZIP holen:** Die Datei zum Hochladen ist das ganze Repository als ZIP, so wie GitHub es baut („Code“ › „Download
   ZIP“). Die `SKILL.md` liegt im Hauptordner, alles, was der Skill liest, daneben; Prüfprogramm, Git-Dateien und Prüffälle
   bleiben beim Herunterladen weg (`.gitattributes`). Die Anleitung für Einsteiger steht in
   [`0-start-hier/langdock.md`](../0-start-hier/langdock.md). Langdock blendet den Ordner obenauf aus, behält die
   Zusatzdateien im Skill, und der Agent liest sie (so mit der früheren, eigens gebauten ZIP am 24.11.2026 getestet). Ob
   Langdock die ZIP von GitHub genauso annimmt: [OFFEN: mit dem ersten Upload bestätigen]. Die Regeln für die ZIP prüft
   `.github/pruefung/pruefe_download.py`.
2. **Hochladen:** Plugins › „Erstellen“ › „Skill“ › „skill hochladen“ › ZIP wählen › im Dialog „Skill konfigurieren“ auf
   „Importieren“. Lehnt Langdock die Datei ab, steht der Grund nur wenige Sekunden oben im Dialog (häufig: ein ungültiger
   Kopf in der `SKILL.md`). Im Test am 23.11.2026:
   - Die ZIP des ganzen Repositorys lehnte Langdock mit „Blocked file type ".zip" found“ ab, weil damals eine fertige ZIP
     darin lag. Seit 24.11.2026 liegt keine ZIP mehr im Repository, und die `SKILL.md` steht im Hauptordner.
   - Eine einzelne `SKILL.md` nahm Langdock ohne Warnung an, dann fehlen die Zusatzdateien. Prüfen: Im Dialog „Skill
     konfigurieren“ müssen unter „DATEIEN“ die Ordner stehen.
   - Jede hochgeladene Fassung steht unter demselben Namen, und in der Auswahl am Agenten stand eine alte Fassung oben. Vor
     dem Hochladen einer neuen Fassung die alte entfernen: Plugins › Skill anklicken › „…“ › „Löschen“.
3. **Einschalten:** Skill öffnen › „Hinzufügen“. Erst dann wirkt er im normalen Chat. Je Person gehen höchstens 30
   hinzugefügte Skills; dann ist der Knopf grau. Ausweg und ohnehin unsere Empfehlung: den Skill an einen geteilten Agenten
   hängen (Agent › „Skills“ › „Add skill“) und dort arbeiten.
4. **Starten:** im Agenten „Richte unser KI-Betriebssystem ein.“
5. **Fragebögen:** Der Agent kann Fragen als Fragebogen mit Optionen stellen. Im Test zeigte Langdock Text, den der Agent in
   derselben Antwort vor einem Fragebogen schrieb, erst an, als die ganze Antwort fertig war. Hängt der Agent mehrere
   Fragebögen aneinander, sieht die Person seine Vorschläge nicht. Solange ein Fragebogen offen ist, zeigt Langdock „Arbeitet
   seit …“, als hinge der Agent (Test 23.11.2026). Der Einrichtungs-Skill stellt deshalb alle Fragen als normalen Text. Sieht
   die Person einen Vorschlag nicht, hilft: „Zeig mir das bitte als normale Nachricht.“
6. **Zeit einplanen:** Im Durchlauf am 19.11.2026 brauchte der Agent je Antwort 5 bis 64 Sekunden; alle Schritte 0 bis 10
   mit 37 Nachrichten dauerten rund 21 Minuten, ohne Nachdenkzeit der Person. Mit echten Antworten und dem Setzen der
   Schalter rechne mit ein bis zwei Stunden. Nach Schritt 5 und 7 bietet der Skill eine Pause an; mit „weiter mit der
   Einrichtung“ geht es später weiter.

## So erkennt der Einrichtungs-Skill dieses Tool
- **Woran du merkst, dass du in Langdock läufst:** Ein eindeutiges Merkmal, an dem das Modell selbst Langdock erkennt:
  [OFFEN: in der Doku nicht beschrieben]. Hinweise sind die eingebauten Skills „Platform Help“ und „Skill Creator“ in normalen
  Chats ([Doku](https://docs.langdock.com/en/using-langdock/skills/system-skills)). Bist du unsicher, frag die Person, ob sie im
  Browser `app.langdock.com` geöffnet hat.
- **Welche Integrationen du hast:** Nenn die Aktionen aus deiner eigenen Werkzeugliste und ordne sie nach Mail, Kalender,
  Ablage, Chat, CRM und Sonstiges, je mit „lesen“, „schreiben“, „senden“. Achtung: Hat ein Agent viele Aktionen, sucht er erst
  die passenden heraus („Searching for tools“). Deine Liste kann also unvollständig sein
  ([Doku](https://docs.langdock.com/en/using-langdock/guides/integrations/using-integrations)). Im normalen Chat hast du nur
  Integrationen, die die Person mit „@“ hinzufügt oder die an einem aktiven Skill hängen
  ([Chat](https://docs.langdock.com/en/using-langdock/chat/tools/actions-in-chat), [Skills](https://docs.langdock.com/en/using-langdock/skills/skills-integrations)).
- **Mit wessen Verbindung du arbeitest:** Verbindungen gehören der Person und lassen sich nicht teilen. Im Agenten nutzt
  jede Person, die gerade schreibt, ihr eigenes Konto; hat sie keins, wird sie aufgefordert, sich zu verbinden. Ausnahme: Am
  Agenten ist eine „preselected connection“ gesetzt, dann handeln alle mit diesem Konto
  ([Verbindungen](https://docs.langdock.com/en/using-langdock/integrations/connections),
  [Agent](https://docs.langdock.com/en/using-langdock/agents/configuration)). Ordner-Wissen prüft Langdock je Person mit
  ihrer eigenen Verbindung; was sie im Quellsystem nicht lesen darf, findet der Agent für sie nicht. Der Abgleich läuft über
  die Verbindung der Person, die den Ordner angehängt hat; verlässt sie den Workspace, hört er auf
  ([Ordner-Abgleich](https://docs.langdock.com/en/using-langdock/guides/integrations/folder-sync)).
- **Wo die Person nachschaut:** Ihre eigenen Verbindungen unter „Plugins“ ([Doku](https://docs.langdock.com/en/using-langdock/integrations/connections)),
  im Chat mit „@“ die Liste „Integrations“, am Agenten die Zeile „Integrations“. Was im Workspace an oder aus ist, sieht nur der
  Admin: Workspace settings › Integrations › Integration wählen › „Scopes and Action Access“ › „Action view“
  ([Doku](https://docs.langdock.com/en/admin/manage-integrations/manage-action-access)).
