# ChatGPT
Stand: 17.11.2026 · Angaben ändern sich schnell; prüf sie am Doku-Link.

**Tarif:** ChatGPT Business oder ChatGPT Enterprise (bzw. Edu). Nur dort gehen Daten des Workspaces standardmäßig nicht ins
Training, und OpenAI schließt einen Vertrag zur Auftragsverarbeitung ab ([Business-Datenschutz](https://help.openai.com/en/articles/8798634-managing-data-sharing-and-privacy-in-chatgpt-business),
[Enterprise Privacy](https://openai.com/enterprise-privacy/)). Wer Daten in Europa speichern will, braucht einen neuen
Enterprise- oder Edu-Workspace (siehe unten). Private Tarife (Free, Go, Plus, Pro) sind für echte Firmendaten nicht gedacht.

**Was gut und was schwierig ist:** Gut ist, dass ChatGPT alle Bausteine mitbringt: geteilte Projekte mit Anweisung und
Dateien, Skills, Apps mit fein einstellbaren Aktionen und geplante Aufgaben. Schwierig ist, dass das Wissen an mehreren
Stellen liegen muss, weil Projektdateien auf 40 begrenzt sind und geplante Aufgaben sie nicht lesen. Dazu ändern sich
Namen und Menüs oft (aus dem App-Verzeichnis wurde im Juli 2026 das Plugin-Verzeichnis,
[Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)), prüf Klickpfade also am Link.

## Wo kommt was hin?
| Was | Wohin in ChatGPT (Klickpfad) | Grenzen | Beleg |
| --- | --- | --- | --- |
| Kern-Anweisung ([4-vorlagen/AGENTS.md](../4-vorlagen/AGENTS.md)) | Anweisungen eines geteilten Projekts (Projekt anlegen › Anweisungen; teilen mit der Gruppe oder per Workspace-Link). Zusätzlich gibt es im Admin-Bereich unter **General** ein Feld für „workspace-wide instructions“. Was nicht ins Feld passt, als Skill ablegen und mit dem Workspace teilen. | Projekt-Anweisungen gelten nur im Projekt; Chats außerhalb kennen sie nicht. Höchstens 100 Mitwirkende je Projekt. Geteilte Projekte nutzen keine persönlichen Anweisungen und kein Gedächtnis von außerhalb. [OFFEN: Zeichengrenze der Projekt-Anweisungen] [OFFEN: ob die workspace-wide instructions in jedem Chat wirken und wie lang sie sein dürfen] | [Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Release Notes Business](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes) · [Release Notes Enterprise](https://help.openai.com/en/articles/10128477-chatgpt-enterprise-and-edu-release-notes) |
| Persönliche Anweisung ([4-vorlagen/persoenliche-anweisung.md](../4-vorlagen/persoenliche-anweisung.md)) | Einstellungen › Personalisierung › „Enable customization“ an › Feld „Custom Instructions“. Dazu das Gedächtnis (ebenfalls unter Personalisierung). | Höchstens 5.000 Zeichen in Business und Enterprise. Gilt sofort in allen Chats, aber nicht in geteilten Projekten. Ob es Gedächtnis gibt, entscheidet der Workspace-Besitzer. | [Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) · [Gedächtnis Business](https://help.openai.com/en/articles/9295112-memory-faq-business-version) |
| Wissensbasis ([4-vorlagen/kontext/](../4-vorlagen/kontext/)) | Dateien des geteilten Projekts. Alternativ eine Ablage als App (z. B. Google Drive, SharePoint), die ChatGPT live durchsucht. | Höchstens 40 Dateien je Projekt (Business, Enterprise, Edu). Geplante Aufgaben lesen keine Projektdateien. Laut Release Notes Enterprise wurde der vom Admin verwaltete Abgleich („apps with sync“) am 16.10.2026 eingestellt; an seiner Stelle stehen die Live-Apps. Andere Hilfeseiten beschreiben ihn noch. [OFFEN: ob das auch für Business gilt] | [Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Apps mit Abgleich](https://help.openai.com/en/articles/10847137-chatgpt-synced-connectors) · [Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) |
| Index ([4-vorlagen/kontext/index.md](../4-vorlagen/kontext/index.md)) | Als Datei ins geteilte Projekt. Reichen die 40 Dateien nicht, den Haupt-Index in die Projekt-Anweisungen schreiben. | Zählt zu den 40 Dateien. Für geplante Aufgaben den Index in den Skill oder die Aufgabe selbst schreiben. | [Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) |
| Landkarte ([4-vorlagen/kontext/landkarte.md](../4-vorlagen/kontext/landkarte.md)) | Als Datei ins geteilte Projekt; die ⛔-Grenzen zusätzlich in die Kern-Anweisung. | Geplante Aufgaben sehen die Datei nicht: Grenzen, die eine Aufgabe braucht, gehören in ihren Auftrag. | [Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) |
| Skills ([3-skills/](../3-skills/)) | Seitenleiste › Plugins › Reiter Skills: im Chat oder im Skill-Editor bauen oder eine Skill-Datei hochladen; über ••• › Share mit Personen, Gruppen oder dem Workspace teilen. Aufruf mit @ oder über **+** › More; ChatGPT nimmt einen passenden Skill auch selbst. | In Enterprise und Edu standardmäßig aus (Beta); der Admin schaltet sie unter **Permissions & roles** für Rollen frei, dort auch Hochladen, Teilen und Veröffentlichen. Hochgeladene Skills werden vorher geprüft. Festlegen, dass nur der Besitzer teilt und veröffentlicht. [OFFEN: ob Business diese Schalter für Skills hat] | [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Rollen](https://help.openai.com/en/articles/11750701-managing-feature-access-with-role-based-access-control-in-chatgpt) |
| Prüffälle ([3-skills/_pruef-faelle/](../3-skills/_pruef-faelle/)) | Außerhalb der Skills ablegen, z. B. als Datei im Projekt „Prüfer“. Laufen lassen in einem temporären Chat, Variante ohne Personalisierung (vor der ersten Nachricht wählen). | Ein temporärer Chat ohne Personalisierung nutzt weder Gedächtnis noch persönliche Anweisung noch Plugins (also auch keine Apps und Skills). Für Prüffälle, die einen Skill brauchen: Gedächtnis aus und ein Projekt mit Gedächtnis nur im Projekt. Die Wahl lässt sich im Chat nicht mehr ändern. | [Temporärer Chat](https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt) · [Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| Prüfer ([3-skills/pruefer/](../3-skills/pruefer/SKILL.md)) | Eigenes Projekt „Prüfer“ mit der Prüfer-Anleitung als Anweisung, oder als Skill. | Ein eigenes Projekt hält den Prüfer frei vom Verlauf des Arbeits-Chats; geteilte Projekte haben automatisch Gedächtnis nur im Projekt. | [Projekte](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Ampel und Regeln ([4-vorlagen/regeln/](../4-vorlagen/regeln/)) | Ampel in die Kern-Anweisung. Rot schaltet der Admin technisch ab: Admin-Konsole › Plugins (früher Apps) › App › Aktionen. | Nur die technische Sperre hält den Agenten auf. Manche Apps haben keine einzeln schaltbaren Aktionen; dann geht nur die ganze App an oder aus. | [Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps) |
| Automatisierungen ([4-vorlagen/automatisierungen/auftrag-vorlage.md](../4-vorlagen/automatisierungen/auftrag-vorlage.md)) | Bereich Scheduled: Aufgabe mit Zeitplan anlegen, oder ereignisgesteuert (App unter Einstellungen › Apps verbinden, dann Auslöser, Bedingung und Prompt prüfen). Den Auftrag vollständig in die Aufgabe schreiben. Alternative: Workspace Agents mit eigenem Zeitplan. | Ereignisse nur aus Gmail, Slack und GitHub. Höchstens 10 aktive Aufgaben in Business, 15 in Enterprise; höchstens einmal pro Stunde. In Enterprise und Edu muss der Admin „Allow event-triggered scheduled tasks“ einschalten (Standard aus). Aufgaben in einem Projekt lesen dessen Dateien nicht. [OFFEN: ob eine geplante Aufgabe einen Skill nutzen kann] | [Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) · [Workspace Agents](https://help.openai.com/en/articles/20001143-chatgpt-workspace-agents-for-enterprise-and-business) |
| Logbuch ([4-vorlagen/lernschleife/logbuch.md](../4-vorlagen/lernschleife/logbuch.md)) | Eine Liste in einer App (z. B. Tabelle oder Datenbank), bei der für ChatGPT nur die Aktion „anlegen“ eingeschaltet ist: Admin-Konsole › Plugins › App › Aktionen › benutzerdefiniert. | Geht nur, wenn die App einzeln schaltbare Aktionen hat. [OFFEN: welche Apps eine reine Anlege-Aktion anbieten] | [Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps) |
| OS-Check ([4-vorlagen/lernschleife/os-check.md](../4-vorlagen/lernschleife/os-check.md)) | Als Skill ablegen und als geplante Aufgabe (z. B. wöchentlich) laufen lassen; bis zur Klärung unten die Anleitung direkt in den Prompt der Aufgabe schreiben. | Die Aufgabe liest keine Projektdateien, also auch nicht Index und Landkarte. [OFFEN: ob eine geplante Aufgabe einen Skill nutzen kann] | [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) |

## Was du abschalten musst
Was rot ist, schaltet der Admin oder Besitzer des Workspaces ab, nicht die einzelne Person. Trag das Ergebnis in die
[Sperren-Checkliste](../4-vorlagen/regeln/sperren-checkliste.md) ein.
- **Apps sind in Business anfangs an**, in Enterprise und Edu anfangs aus. Prüf deshalb in Business jede App, bevor jemand
  echte Daten nutzt ([Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)).
- **Aktionen je App:** In der Admin-Konsole unter Plugins je App festlegen: alle Aktionen, nur lesende Aktionen oder eine
  eigene Auswahl. Sendende, löschende und teilende Aktionen aus. Für neue Aktionen, die der Anbieter später ergänzt,
  „nur neue lesende Aktionen“ oder „neue Aktionen aus“ wählen. Getrennt davon regelt die Einstellung „Plugin permissions“
  (Workspace-Einstellungen › General), wann ChatGPT vorher fragt; „Allow read actions“ liest ohne Frage und fragt vor
  jeder Änderung ([Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)).
- **Eigene MCP-Server** (eigene Anbindungen): In Business legen nur Admins und Besitzer sie an und veröffentlichen sie; in
  Enterprise und Edu kann der Admin das über Rollen an Einzelne geben. ChatGPT fragt vor schreibenden Aktionen meist nach,
  verlass dich aber auf die Sperre, nicht auf die Frage ([Eigene MCP-Server](https://help.openai.com/en/articles/12584461-developer-mode-and-mcp-apps-in-chatgpt)).
- **Skills teilen:** In Enterprise und Edu unter Permissions & roles festlegen, wer Skills teilen, im Workspace
  veröffentlichen und für andere installieren darf ([Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)).
  [OFFEN: ob Business diese Schalter hat]
- **Ereignis-Aufgaben:** In Enterprise und Edu erst einschalten, wenn die erste Automatisierung das Freischalt-Gate
  bestanden hat ([Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)).
- **Gedächtnis-Regel:** Legt im Team fest, ob das Gedächtnis an ist. Der Workspace-Besitzer kann es für alle abschalten,
  jede Person auch für sich unter Einstellungen. Achtung: Schaltet der Besitzer es für den Workspace ab, löscht das die
  gespeicherten Erinnerungen aller Mitglieder ([Gedächtnis Business](https://help.openai.com/en/articles/9295112-memory-faq-business-version)).
  Was dauerhaft gelten soll, gehört ohnehin in die Wissensbasis oder einen Skill, nicht ins Gedächtnis.

## Datenschutz und Datenort
- **Training:** Daten aus Business und Enterprise gehen standardmäßig nicht ins Training, auch Erinnerungen nicht; anders
  nur, wenn ihr ausdrücklich zustimmt, z. B. über Feedback ([Enterprise Privacy](https://openai.com/enterprise-privacy/),
  [Business-Datenschutz](https://help.openai.com/en/articles/8798634-managing-data-sharing-and-privacy-in-chatgpt-business)).
- **Vertrag zur Auftragsverarbeitung:** OpenAI schließt ihn für Business, Enterprise und die API ab, über ein Online-Formular,
  nicht erst auf Anfrage. Kunden aus EWR und Schweiz haben OpenAI Ireland als Vertragspartner
  ([Enterprise Privacy](https://openai.com/enterprise-privacy/), [Vertrag](https://openai.com/policies/data-processing-addendum/)).
- **Datenort:** Speicherung in Europa (EWR und Schweiz) gibt es für neue Workspaces in Enterprise, Edu und ChatGPT for
  Healthcare, ohne Aufpreis; sie gilt nur für Inhalte, nicht für Konto- und Abrechnungsdaten. Business ist dort nicht
  genannt ([Datenort](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt)).
  [OFFEN: ob ein bestehender Workspace nachträglich umziehen kann]
- Trag die Antworten in den [Anbieter-Check](../4-vorlagen/regeln/anbieter-check.md) ein. Keine Rechtsberatung.

## Einrichtungs-Skill bereitstellen
1. Lade die Datei `SKILL.md` aus dem Hauptordner des Repositorys als Skill hoch, so wie es oben in der Zeile „Skills“
   steht (als ZIP: die `SKILL.md` allein in einem Ordner).
2. Leg den Ordner `1-konzept/`, diese Seite, den Ordner `4-vorlagen/` und die Skills aus `3-skills/` dorthin, wo der Agent
   Dateien liest (Zeile „Wissensbasis“ oben). Den Unterordner `3-skills/_pruef-faelle/` lässt du weg, sonst liest der
   Agent beim Testen die erwarteten Antworten mit. Für die Einrichtung reicht das; die Vorlagen verschiebst du danach an ihren Platz.
3. Sag dem Agenten: „Richte unser KI-Betriebssystem ein.“
[OFFEN: ob der Agent zusätzliche Dateien im ZIP des Skills liest; dann könnten die Vorlagen direkt mit in den Skill]

## So erkennt der Einrichtungs-Skill dieses Tool
- **Woran der Agent merkt, dass er in ChatGPT läuft:** an seiner eigenen Umgebung (Name des Produkts in seinen Vorgaben,
  Projekte, Plugins, Scheduled). [OFFEN: OpenAI dokumentiert kein festes Merkmal dafür] Ist er unsicher, fragt er die Person.
- **Welche Apps er hat:** Er nennt die Apps und Werkzeuge aus seiner eigenen Werkzeugliste in diesem Chat, je mit „lesen“,
  „schreiben“, „senden“, soweit erkennbar. Läuft er in einem Projekt oder einem temporären Chat ohne Personalisierung,
  sagt er dazu, dass dort weniger verfügbar sein kann ([Temporärer Chat](https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt)).
- **Wo die Person selbst nachschaut:** verbundene Apps unter Einstellungen › Apps; alles, was der Workspace freigibt, unter
  Seitenleiste › Plugins; die Aktionen je App sieht nur der Admin in der Admin-Konsole unter Plugins
  ([Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt), [Geplante Aufgaben](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt),
  [Admin-Steuerung Apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps)).
- Ablauf der Einrichtung: [betriebssystem-einrichten](../SKILL.md).
