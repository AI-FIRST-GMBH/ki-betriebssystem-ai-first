# Begriffe von A bis Z

| Begriff | Bedeutung |
| --- | --- |
| Admin, Owner | die Person mit Verwaltungsrechten im KI-Tool; nur sie kann Einstellungen für alle ändern |
| Agent | die KI, die mit dem Betriebssystem arbeitet und Aufgaben in mehreren Schritten selbst erledigt |
| API | Schnittstelle, über die Programme miteinander sprechen, ohne Oberfläche |
| Ampel | 🟢 macht der Agent selbst, 🟡 fragt er vorher, 🔴 tut er nie. Gilt für Handlungen, nicht für Skills |
| Änderungsvorschlag | eine Änderung, die erst nach Freigabe gilt: im Start-Weg ein Vorschlag im Chat, im Ausbau-Weg ein Pull Request |
| Anweisung | eine Regel, die nur als Text gilt. Der Agent hält sich daran, aber nichts hält ihn auf |
| Auftrag | Datei je Automatisierung: Skill, Auslöser, Tools, Ergebnisort, was sie nie darf |
| Automatisierung | eine Aufgabe, die der Agent ohne Bitte erledigt, nach Zeitplan oder Ereignis |
| Bereich | ein Ordner in der Wissensbasis für ein Arbeitsgebiet, mit einem Besitzer |
| CI | automatische Prüfung bei jeder Änderung in einem Repository (englisch „Continuous Integration“), z. B. mit GitHub Actions |
| Evals | englisch für Prüffälle; manche Tools haben dafür eine eigene Funktion |
| Freigabe-Katalog | Liste, was eine Automatisierung nach welcher Antwort eines Menschen tun darf |
| Besitzer | die Person (Rolle), die entscheidet, was in einem Bereich oder Skill gilt |
| Connector | die Verbindung des Agenten zu einem Tool, angemeldet mit dem Konto der Person |
| Cowork | Arbeitsbereich in Claude (und in Microsoft Copilot), in dem der Agent längere Aufgaben erledigt, auch nach Zeitplan |
| Entwurf | was der Agent nach außen höchstens erzeugt. Senden tut der Mensch |
| „Fertig heißt …“ | die Prüfkriterien eines Skills: woran man ein gutes Ergebnis erkennt |
| Freischalt-Gate | Testlauf, Gegenprobe der Sperren und Freigabe, bevor eine Automatisierung läuft |
| „Fürs Wiki: …“ | so meldet jemand im Team neues Wissen an den Agenten; der Besitzer des Bereichs gibt es frei |
| Human on the Loop | der Mensch steht über der Schleife statt in jedem Schritt: setzt Ziel und Kriterien, prüft Belege, entscheidet an teuren Stellen |
| Index | das Inhaltsverzeichnis der Wissensbasis, erzeugt aus den Beschreibungen der Dateien |
| Kern-Anweisung | die kurze Datei, die für alle gilt und die der Agent immer zuerst liest (`AGENTS.md`) |
| KI-Richtlinie | Regeln für die Menschen im Team: welche Tools erlaubt sind, welche Daten in KI-Tools dürfen, wie mit Ergebnissen umgegangen wird. Nicht dasselbe wie die Regeln, die der Agent mitliest |
| KI-Tool | das Programm, in dem der Agent läuft, z. B. Claude, ChatGPT, Langdock oder Microsoft Copilot |
| Kontext-Hinweis | ein Logbuch-Eintrag, wenn Wissen fehlt oder der Wissensbasis widerspricht, mit Quelle |
| Landkarte | das Verzeichnis der Daten außerhalb der Wissensbasis, mit den Grenzen dort (⛔) |
| Lernschleife | alle Wege, auf denen das System durch Korrekturen und neues Wissen besser wird |
| Markdown | einfaches Textformat mit wenigen Zeichen für Überschriften und Listen (`#`, `-`); alle Dateien hier sind Markdown (`.md`) |
| Logbuch | ein kurzer Eintrag je erledigter Aufgabe: was, wann, welcher Skill, Link |
| MCP | offener Standard, über den Agenten mit Tools verbunden werden |
| Mess-Fall | eine eingefrorene Frage oder Bitte, mit der man Auffindbarkeit und Skill-Wahl misst |
| OS-Check | der wöchentliche Check, ob das System funktioniert |
| persönliche Anweisung | Rolle, Ziele und Antwortstil einer Person; liegt nur bei ihr |
| Prompt | der Text, mit dem du der KI eine Aufgabe gibst |
| Prüfer | ein zweiter, unabhängiger Agent, der ein Ergebnis mit Beleg prüft |
| Prüffall | eine Beispiel-Aufgabe mit erwartetem Ergebnis, mit der man einen Skill testet |
| Pull Request | im Repository ein Änderungsvorschlag, den ein Mensch prüft und freigibt, bevor er gilt |
| Quellenmarke | kurze Angabe an einer Aussage, woher sie stammt, z. B. [Ansage Vertriebsleitung, 07.10.2026] |
| Regeln | was der Agent selbst darf, was er vorher fragt und was er nie tut, dazu die Sperren im Tool; die KI liest sie bei jeder Aufgabe mit (nicht dasselbe wie die KI-Richtlinie) |
| Repository | ein versionierter Ordner (z. B. auf GitHub), der jede Änderung festhält |
| Skill | eine schriftliche Anleitung für eine wiederkehrende Aufgabe, im offenen Standard `SKILL.md` |
| Sperre | eine technische Grenze: das Tool verhindert eine Aktion |
| Start-Weg, Ausbau-Weg | Start-Weg: alles im KI-Tool, ohne Programmieren. Ausbau-Weg: alles als Dateien in einem Repository |
| Subagent | ein zweiter Agent, den der Agent für eine Teilaufgabe startet und der nur sieht, was er ihm mitgibt |
| Thread | ein Antwortverlauf unter einer einzelnen Nachricht in einem Chat-Tool |
| Tools | die Systeme, mit denen der Agent arbeitet, etwa Mail, Kalender, CRM und Ablage |
| Vertrag zur Auftragsverarbeitung | Vertrag nach Datenschutzrecht, in dem der Anbieter zusagt, eure Daten nur nach euren Vorgaben zu verarbeiten (kurz AVV, englisch DPA) |
| Werkzeug | eine einzelne Aktion eines Connectors, etwa „Mail senden“ |
| Wissensbasis | das Firmenwissen als Textdateien, eine Themen-Datei je Thema, mit Index und Landkarte; in den Vorlagen der Ordner `kontext/` |
| Workflow | eine Kette von Schritten mit Auslöser, die ein Tool automatisch ausführt (z. B. Zeitplan → Agent → Ergebnis ablegen) |
| Workspace, Tenant | die Umgebung eurer Firma im KI-Tool bzw. in Microsoft 365, mit gemeinsamen Einstellungen |
