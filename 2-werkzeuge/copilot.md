# Microsoft 365 Copilot
Stand: 17.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link.

**Lizenz:** Für das volle System braucht jede Person eine Copilot-Lizenz. Microsoft verkauft sie als Zusatz zu einem
passenden Grundplan (z. B. Microsoft 365 E3, E5, Business Standard oder Business Premium), als „Copilot Business“ für Firmen
bis 300 Personen oder im Paket Microsoft 365 E7 ([Lizenzoptionen](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-licensing)).
Ohne Lizenz gibt es nur Copilot Chat: Agenten dort kennen Anweisungen und das Web, aber kein SharePoint, keine hochgeladenen
Dateien, keine Mails und keine Teams-Chats. SharePoint und hochgeladene Dateien gehen alternativ über nutzungsbasierte
Abrechnung (Copilot Credits), Mails, Teams-Chats und Personen-Daten nur mit Lizenz ([Lizenz und Agenten](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/prerequisites#agent-capabilities-and-licensing-models)).
In der Doku heißt das Produkt inzwischen oft nur „Microsoft Copilot“.

**Was gut und was schwierig ist:** Gut ist, dass Copilot Mail, Kalender, Teams und SharePoint der Person schon kennt und
dabei ihre Rechte und Vertraulichkeits-Labels beachtet; Skills im Format `SKILL.md` lassen sich seit November 2026 direkt in
einen Agenten laden. Schwierig ist, dass die Kern-Anweisung nur in einem Agenten wirkt, höchstens 8.000 Zeichen lang sein darf
und nicht in Wissensdateien ausweichen kann. Dazu kann ein Agent aus dem Agent Builder nichts schreiben oder senden: Logbuch
und Automatisierungen brauchen Copilot Studio oder Power Automate, und die laufen mit den Rechten dessen, der sie gebaut hat.

## Wo kommt was hin?
| Was | Wohin in Copilot (Klickpfad) | Grenzen | Beleg |
| --- | --- | --- | --- |
| Kern-Anweisung ([4-vorlagen/AGENTS.md](../4-vorlagen/AGENTS.md)) | Ein geteilter Agent aus dem Agent Builder: Copilot › **Agents & Skills** › **New agent** › **Skip to configure** › Feld **Instructions**. Danach **Create** › **Share** mit dem Team (Rolle **Can chat**; Besitzer bekommen **Can edit**). | Höchstens 8.000 Zeichen. Nie in Wissensdateien auslagern: Microsoft behandelt Wissen nicht als Anweisung, ein Schutzfilter kann anweisungsartige Sätze darin blockieren, kürzen oder bereinigen, und jeder mit Schreibrecht an der Datei könnte den Agenten umsteuern. Gilt nur im Gespräch mit dem Agenten (Agenten-Liste oder @-Erwähnung); ein Kennzeichen im Eingabefeld zeigt, ob der Agent oder der normale Copilot antwortet. [OFFEN: ob Copilot im Seitenbereich von Word, Outlook und Excel einen eigenen Agenten aufrufen kann] | [Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents) · [Anweisungen schreiben](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-instructions) · [Agent teilen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-share-manage-agents) · [Aufrufwege](https://learn.microsoft.com/en-us/agents/design-guidelines/agent-entry-points) |
| Persönliche Anweisung ([4-vorlagen/persoenliche-anweisung.md](../4-vorlagen/persoenliche-anweisung.md)) | Copilot Chat › **Settings and more** › **Chat settings** › **Personalization** › Kachel **Custom instructions** › **Edit instructions** › **Save instructions**. | Personalisierung und Gedächtnis sind laut Doku Vorschau. Gedächtnis ist standardmäßig an (Admin-Schalter „Enhanced personalization“). Schaltet der Admin oder die Person die Anweisung aus, bleibt der Text gespeichert, wird aber nicht mehr angewendet. [OFFEN: Zeichengrenze] [OFFEN: ob die persönliche Anweisung im geteilten Agenten wirkt] | [Eigene Anweisung](https://support.microsoft.com/en-us/microsoft-365-copilot/customize-how-microsoft-365-copilot-responds-to-you) · [Personalisierung verwalten](https://learn.microsoft.com/en-us/copilot/microsoft-365/copilot-personalization-memory) |
| Wissensbasis ([4-vorlagen/kontext/](../4-vorlagen/kontext/)) | Eigene SharePoint-Bibliothek, eine Word-Datei je Thema. Im Agenten: **Configure** › **Knowledge** › **Browse** (Attach cloud files) › Bibliothek oder Ordner wählen. Schreibrecht nur für Besitzer: Bibliothek › Zahnrad › **Library settings** › **Permissions for this document library** › **Stop Inheriting Permissions**. Versionsverlauf ist in neuen Bibliotheken an (Bibliothek › **Library settings** › **Versioning settings**). | Höchstens 100 SharePoint-Dateien je Agent. Markdown steht nicht in der Liste der Datei-Typen für hochgeladene Dateien, deshalb als `.docx` speichern [OFFEN: welche Datei-Typen SharePoint-Wissen genau liest]. Wer den Agenten nutzt, sieht nur Dateien, für die er selbst Leserechte hat. Hochgeladene Dateien (höchstens 20) sieht dagegen jeder, der den Agenten nutzen darf. Neue Dateien sind erst nach einigen Minuten nutzbar („Preparing“). | [Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge) · [Berechtigungen](https://support.microsoft.com/en-us/office/customize-permissions-for-a-sharepoint-list-or-library-02d770f3-59eb-4910-a608-5f84cc297782) · [Versionsverlauf](https://support.microsoft.com/en-us/office/enable-and-configure-versioning-for-a-list-or-library-1555d642-23ee-446a-990a-bcab618c7a37) |
| Index ([4-vorlagen/kontext/index.md](../4-vorlagen/kontext/index.md)) | Haupt-Index in die Agent-Anweisung (Feld **Instructions**), mit den genauen Dateinamen. Bereichs-Indexe als Word-Dateien in die Bibliothek. | Zählt zu den 8.000 Zeichen. Microsoft rät, Wissensquellen in der Anweisung beim Namen zu nennen. | [Anweisungen schreiben](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-instructions) |
| Landkarte ([4-vorlagen/kontext/landkarte.md](../4-vorlagen/kontext/landkarte.md)) | Die ⛔-Grenzen kurz in die Agent-Anweisung; die ganze Landkarte als Word-Datei in die Bibliothek. | Die Grenzen sind Anweisungen. In einer Wissensdatei könnte der Schutzfilter sie kürzen oder entfernen, deshalb gehören sie in die Anweisung. | [Anweisungen schreiben](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-instructions) |
| Skills ([3-skills/&lt;name&gt;/SKILL.md](../3-skills/)) | Agent Builder: Skill-Ordner als `.zip` packen, dann Agent › **Configure** › **Skills** › **Add** › `.zip` hochladen. Copilot Studio: Agent › Reiter **Build** › **Skills** › **Add skill** › **Upload a skill**. Nie als Wissensdatei. | Agent Builder: höchstens 8 Skills je Agent, `.zip` bis 50 MB, Anleitung unter 20.000 Zeichen, nur `SKILL.md` allein geht nicht. Ein Skill gilt nur in seinem Agenten. Mit Information Barriers (Purview) können nur Admins Skills einbauen. Copilot Studio: welche Skill-Arten gehen, hängt von der Laufumgebung (harness) des Agenten ab. | [Skills in Agenten](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-skills) · [Skill hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-skills) · [Skills in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview) |
| Prüffälle ([3-skills/_pruef-faelle/](../3-skills/_pruef-faelle/)) | Eigener Ordner in SharePoint, den kein Agent als Wissen hat. Zum Testen den Fall im Agenten im Reiter **Try it** eingeben, dort mit **New chat** neu beginnen. | Der Reiter **Try it** folgt denselben Anweisungen wie der fertige Agent, kann aber nicht alles (z. B. keine anderen Agenten per @ erwähnen). [OFFEN: ob „Try it“ Gedächtnis und persönliche Anweisung nutzt] | [Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents) |
| Prüfer ([3-skills/pruefer/](../3-skills/pruefer/SKILL.md)) | Eigener geteilter Agent „Prüfer“ mit der Prüfer-Anleitung als Anweisung; im Arbeits-Chat per @-Erwähnung dazuholen. In Copilot Studio als verbundener Agent: Haupt-Agent › Seite **Agents** › **Add an agent**. | Per @ lassen sich mehrere Agenten in einem Gespräch nutzen. Verbundene Agenten in Copilot Studio sind teils Vorschau; mehr Agenten heißt mehr Wartezeit und mehr zu prüfen. | [Aufrufwege](https://learn.microsoft.com/en-us/agents/design-guidelines/agent-entry-points) · [Andere Agenten anbinden](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-add-other-agents) |
| Ampel und Regeln ([4-vorlagen/regeln/](../4-vorlagen/regeln/)) | Ampel kurz in die Agent-Anweisung. Rot sperrt die IT technisch: Power Platform Admin Center › **Security** › **Data and privacy** › **Data policy** › Richtlinie › **Edit policy** › Connector › **Configure connectors** › **Connector actions**. Wer Agenten nutzen und teilen darf: Microsoft 365 Admin Center › **Agents** › **Settings**. Die Regel-Dateien liegen für Menschen in der Bibliothek. | Die Sperre einzelner Aktionen gilt für Copilot Studio und Power Automate, nicht für eigene Connectoren. Ein Agent aus dem Agent Builder hat ohnehin keine Aktionen. Einstellen kann das nur, wer System Administrator in der Power Platform ist. | [Aktionen sperren](https://learn.microsoft.com/en-us/power-platform/admin/connector-action-control) · [Agenten-Einstellungen](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-settings) · [Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents) |
| Automatisierungen ([4-vorlagen/automatisierungen/auftrag-vorlage.md](../4-vorlagen/automatisierungen/auftrag-vorlage.md)) | Copilot Studio: Agent mit Auslöser (z. B. „Recurrence“ für einen Zeitplan oder „When an item is created in SharePoint“). Oder ein Power-Automate-Flow. Für einfache Berichte reicht ein geplanter Prompt: unter einer Nachricht in Copilot Chat **Schedule this**. | Auslöser in Copilot Studio nutzen nur die Anmeldung des Erstellers; wer den Agenten nutzt, kommt so an dessen Daten. Jeder Auslöser verbraucht Copilot Credits. Ein geteilter Flow nutzt die eingebauten Verbindungen seines Erstellers, außer eine Verbindung ist auf „Provided by run-only user“ gestellt. Geplante Prompts brauchen eine Lizenz und gehen zunächst nicht in Teams, Outlook und mobil. [OFFEN: ob ein geplanter Prompt einen eigenen Agenten aufrufen kann] | [Auslöser](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about) · [Flow teilen](https://learn.microsoft.com/en-us/power-automate/create-team-flows) · [Geplante Prompts](https://support.microsoft.com/en-us/topic/schedule-your-most-used-copilot-prompts-29dfd5fb-211a-4515-88a6-730b8074e489) |
| Logbuch ([4-vorlagen/lernschleife/logbuch.md](../4-vorlagen/lernschleife/logbuch.md)) | SharePoint-Liste. Schreiben über die Aktion **Create item** des SharePoint-Connectors in einem Copilot-Studio-Agenten oder Flow; **Delete item** über die Aktionssperre (Zeile „Ampel“) verbieten. Lesen kann ein Agent die Liste als Wissen (**Knowledge** › **Browse** › **Recent lists**). | Ein Agent aus dem Agent Builder kann nicht schreiben. Als Wissen höchstens eine Liste je Agent, bis 20.000 Zeilen. Der Eintrag läuft mit der Anmeldung der Verbindung (siehe Automatisierungen). [OFFEN: ob und wie der Ersteller je Eintrag mitgeschrieben wird] Auswertung und Mitschrift mit IT und Betriebsrat klären. | [SharePoint-Connector](https://learn.microsoft.com/en-us/connectors/sharepointonline/) · [Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge) · [Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents) |
| OS-Check ([4-vorlagen/lernschleife/os-check.md](../4-vorlagen/lernschleife/os-check.md)) | Zuerst wöchentlich von Hand im Agenten. Später als Copilot-Studio-Agent mit Auslöser „Recurrence“, oder als geplanter Prompt in Copilot Chat. | Wie bei Automatisierungen: Ersteller-Rechte und Copilot Credits. Ein kurzer Takt kostet viele Credits. [OFFEN: ob ein geplanter Prompt Skills und Wissen des Agenten nutzt] | [Auslöser](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about) · [Geplante Prompts](https://support.microsoft.com/en-us/topic/schedule-your-most-used-copilot-prompts-29dfd5fb-211a-4515-88a6-730b8074e489) |

## Was du abschalten musst
Das stellt die IT ein, nicht die einzelne Person: im Microsoft 365 Admin Center und, sobald Copilot Studio oder Power
Automate im Spiel sind, im Power Platform Admin Center. Trag das Ergebnis in die
[Sperren-Checkliste](../4-vorlagen/regeln/sperren-checkliste.md) ein.
- **Senden, löschen, teilen in Copilot Studio und Power Automate:** In der Data Policy je Connector die Aktionen einzeln
  sperren, z. B. Mail senden, Element oder Datei löschen, Teilen. Für Aktionen, die der Anbieter später ergänzt, die
  Standard-Einstellung auf „Block“ setzen. Das darf nur ein System Administrator; Auslöser lassen sich bisher nur per
  PowerShell sperren ([Aktionen sperren](https://learn.microsoft.com/en-us/power-platform/admin/connector-action-control)).
  Auch Auslöser für selbst laufende Agenten kann die IT in der Data Policy verbieten ([Auslöser](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about)).
- **Agent Builder:** Diese Agenten haben keine Aktionen, also nichts zu sperren ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents)).
  [OFFEN: ob Copilot selbst, ohne Agent, Mails senden oder Dateien teilen kann und wo die IT das abschaltet]
- **Wer Agenten nutzt und teilt:** Microsoft 365 Admin Center › **Agents** › **Settings**: **User access** (wer Agenten
  nutzen darf), **Sharing** (wer mit der ganzen Firma teilen darf; Teilen mit einzelnen Personen bleibt immer möglich),
  **Agent and plugin access** (nur Agenten von Microsoft und aus der eigenen Firma)
  ([Agenten-Einstellungen](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-settings)). Agenten bauen
  lässt sich nicht getrennt abschalten, solange Agenten an sind ([Agent teilen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-share-manage-agents)).
- **Hochgeladene Dateien:** Jeder, der einen Agenten nutzen darf, bekommt Antworten aus dessen hochgeladenen Dateien.
  Vertrauliches deshalb nur in SharePoint mit Rechten, nie hochladen ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
- **Gedächtnis:** Es ist standardmäßig an. Die Teamregel (an oder aus) setzt der Tenant-Admin über den Schalter
  „Enhanced personalization“ (per Microsoft Graph); ist er aus, kann die Person Gedächtnis und persönliche Anweisung nicht
  einschalten. Sonst schaltet jede Person selbst unter **Settings** › **Personalization**. Der Admin kann nicht festlegen,
  was ins Gedächtnis kommt, und Aufbewahrungs-Richtlinien aus Purview gelten dafür nicht
  ([Personalisierung verwalten](https://learn.microsoft.com/en-us/copilot/microsoft-365/copilot-personalization-memory)).
  Für Prüffälle Gedächtnis aus.
- **Websuche:** Abschalten über die Richtlinie „Allow web search in Copilot“ im Cloud Policy Service für Microsoft 365
  ([Websuche](https://learn.microsoft.com/en-us/copilot/microsoft-365/manage-public-web-access)).

## Datenschutz und Datenort
- Copilot hält laut Microsoft die DSGVO und die EU-Datengrenze (EU Data Boundary) ein. Prompts, Antworten und Daten aus
  Microsoft 365 trainieren keine Grundmodelle ([Datenschutz Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)).
- Ausnahme: Modelle von Anthropic sind derzeit von der EU-Datengrenze ausgenommen. Ob sie genutzt werden, entscheidet der
  Admin ([Datenschutz Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)).
- Websuche: Copilot schickt eine kurze Suchanfrage an Bing. Für diese Anfragen gelten weder der Vertrag zur
  Auftragsverarbeitung (DPA) noch die EU-Datengrenze; Microsoft ist dafür selbst Verantwortlicher
  ([Websuche](https://learn.microsoft.com/en-us/copilot/microsoft-365/manage-public-web-access)).
- Hochgeladene Dateien eines Agenten liegen in der Standard-Region des Tenants
  ([Wissen hinzufügen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge)).
- Keine Rechtsberatung. Klärt Vertrag, Datenort und Modelle mit Datenschutz und IT, Fragen dazu in
  [4-vorlagen/regeln/anbieter-check.md](../4-vorlagen/regeln/anbieter-check.md).

## Einrichtungs-Skill bereitstellen
1. Lade die Datei `SKILL.md` aus dem Hauptordner des Repositorys als Skill hoch, so wie es oben in der Zeile „Skills“
   steht (als ZIP: die `SKILL.md` allein in einem Ordner).
2. Leg den Ordner `1-konzept/`, diese Seite, den Ordner `4-vorlagen/` und die Skills aus `3-skills/` dorthin, wo der Agent
   Dateien liest (Zeile „Wissensbasis“ oben). Den Unterordner `3-skills/_pruef-faelle/` lässt du weg, sonst liest der
   Agent beim Testen die erwarteten Antworten mit. Für die Einrichtung reicht das; die Vorlagen verschiebst du danach an ihren Platz.
3. Sag dem Agenten: „Richte unser KI-Betriebssystem ein.“
[OFFEN: ob der Agent zusätzliche Dateien im ZIP des Skills liest; dann könnten die Vorlagen direkt mit in den Skill]

## So erkennt der Einrichtungs-Skill dieses Tool
- **Woran du merkst, dass du in Copilot läufst:** Du bist ein Agent in Microsoft 365 Copilot, wenn deine Anweisung im
  Agent Builder oder in Copilot Studio steht und die Person dich über die Agenten-Liste oder per @ aufruft; im Eingabefeld
  steht dann dein Name als Kennzeichen ([Aufrufwege](https://learn.microsoft.com/en-us/agents/design-guidelines/agent-entry-points)).
  Bist du unsicher, frag die Person, wo sie gerade tippt.
- **Deine eigene Werkzeugliste:** Nenne, was du gerade nutzen kannst: Wissensquellen (SharePoint, OneDrive, Mails, Teams,
  Listen, Webseiten, Connectoren), Fähigkeiten (Code-Interpreter, Bilder erzeugen, Websuche), deine Skills und, nur in
  Copilot Studio, deine Aktionen. Im Agent Builder hast du keine Aktionen, also auch kein Lesen, Schreiben oder Senden
  außerhalb deines Wissens ([Agent bauen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents)).
  [OFFEN: ob ein Agent seine eingestellten Wissensquellen und Skills zuverlässig selbst auflisten kann]
- **Wo die Person nachschaut:** Agent Builder: Copilot › **All agents** › beim Agenten **...** › **Edit** › Reiter
  **Configure**, dort **Knowledge**, **Skills** und die Schalter für Fähigkeiten
  ([Agent teilen](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-share-manage-agents)).
  Copilot Studio: Agent › Reiter **Build** (Skills, Tools, Wissen) und Seite **Agents**
  ([Skills in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview)).
  Mit Lizenz schaltet `-developer on` im Chat Debug-Karten ein, die zeigen, ob und wie Copilot eine Erweiterung
  auswählt; `-developer off` schaltet sie aus ([Lizenz und Agenten](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/prerequisites)).
  Was die IT gesperrt hat, sieht nur die IT: Microsoft 365 Admin Center › **Agents** › **Settings** und die Data Policy im
  Power Platform Admin Center.
