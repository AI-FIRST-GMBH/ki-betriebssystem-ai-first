# Changelog

Je Stand: Datum und was neu ist.

## 25.11.2026 · Erst bauen, dann ins Team. Copilot vorerst heraus
- Das Vorgehen erzählt jetzt dieselbe Reihenfolge wie README und Schritt 0: Erst baust du den Agenten, dann bringst
  du ihn ins Team. Phase 2 heißt „Ausbau mit dem Team“, der eigene erste Skill ist im Workshop das Beispiel
- `plattformen/copilot.md` ist gelöscht: Die Seite war nie durchgespielt und hatte bekannte Lücken. Lieber weniger und
  sauber. Die Spalte „Microsoft Copilot“ in den sechs Baustein-Seiten und in der Übersicht ist mit entfallen. Der letzte
  Stand: `git show c019d70:plattformen/copilot.md`. Die Seite kommt später als eigene, geprüfte Fassung zurück
- Die Kürzungsregel für die Anweisungen (zuerst „Dateien und konkurrierende Skills“, nie Ampel und „Wichtige Regeln“)
  steht jetzt in der Agent-Seite und im Ablauf statt auf der Copilot-Seite
- Tests: Die Tore für Plattform-Seiten gelten für jede Datei im Ordner `plattformen`. Neu:
  `test_copilot_seite_ist_herausgenommen`

## 25.11.2026 · Drei Kanten aus der Konzept-Prüfung
Drei Prüfer haben nur das Konzept geprüft (Prinzipien gegen Vorlagen, Tragfähigkeit ohne Plattform, roter Faden für
Einsteiger). Alle drei: trägt mit Einschränkungen, kein Fund bricht es. Behoben sind drei Stellen:
- „Was fest ist“ stand an drei Stellen verschieden. Jetzt sagt jede Baustein-Seite es unter „Bleiben muss“, die README
  verweist darauf, und der Ablauf trägt dieselben sechs Sätze wortgleich („Was immer bleibt“). Ein Test hält sie gleich
- Der Ablauf nennt zwei Voraussetzungen der Governance: Aktionen abschalten können, eigenes Konto je Person
- Schaubild in der README zeigt jetzt auch die Automatisierungen und sagt, dass „Tools“ kein Baustein ist. Die
  Lernschleife sagt klar: Skills ändert ein Mensch, Wissen schreibt der Agent nach Freigabe
Neu offen, zu klären mit dem Autor der Vorlagen: Wer gibt an einem Haltepunkt frei, der Nutzer oder eine Rolle. Stufe 1
der Automatisierung ist schon Teil des Grundaufbaus. Profil und Governance-Handbuch liegen außerhalb der Lernschleife.
Offen für die Redaktion: erst bauen und dann ins Team (README, Schritt 0) oder Team zuerst (Vorgehen).

## 25.11.2026 · Was das Repository verspricht
Entscheidung nach zwei Prüfrunden, die fast nur Funde zur Bedienung der Plattformen brachten: Fest sind die sechs
Bausteine und ihre Prinzipien. Die Vorlagen sind ein Vorschlag. Die Plattform-Seiten sind eine Hilfe mit Datum, im
Zweifel gilt die Plattform. Das steht jetzt oben auf beiden Plattform-Seiten, in der Übersicht, in der README und in
Regel 4 des Ablaufs. Funde zu Klickwegen gelten damit als Verschleiß, nicht als Mangel. Test: `VersprechenTest`.

Auf Konzept-Ebene offen, zu klären mit dem Autor der Vorlagen: Stufe 2 der Automatisierung gegen „Der Agent ändert
nie selbst einen Skill“. Freigabegrenzen fehlen im Governance-Handbuch. Vertrauliches nur in gelben und roten Skills,
der grüne Pflege-Skill liest aber alle Textdateien. Reihenfolge von Wissen und Skills im Vorgehen und im Ablauf.

## 25.11.2026 · Eigene Umbau-Fehler zurückgenommen
Eine Verlust-Prüfung hat die umgeschriebenen Dateien mit dem Stand vor dem Umbau verglichen. Zurückgenommen ist nur,
was beim Umschreiben schlechter geworden war, alles auf der Langdock-Seite: zwei Doku-Links wieder da, der Hinweis, dass
Knöpfe in der deutschen Oberfläche anders heißen können, wieder da, zwei Aussagen zu OneDrive wieder so vorsichtig wie
vorher („nennt die Doku nicht“ statt „geht nicht“), ein offener Punkt wieder unter „Noch offen“. Die übrigen Funde
dieser Runde sind bewusst nicht behoben.

## 24.11.2026 · Widersprüche und Lücken nach der zweiten Prüfung
Vier unabhängige Prüfer (Verweise, Widersprüche, je ein Durchlauf als KI für Langdock und Copilot).
- Widersprüche behoben: Der Index-Prompt ging von einem leeren Index aus. „Aktiv“ hatte zwei Bedingungen. „Drei Werte“
  bei vier Stellen. „Bleiben muss“ ohne das Kürzel. Zwei Regeln der KI widersprachen dem eigenen Ablauf. Zwei Verweise
  auf die Copilot-Seite zeigten ins Leere. Die Anweisungs-Vorlage hat leer 8.000 Zeichen, nicht 8.001
- Langdock-Lücken geschlossen: Der Technik-Test hat jetzt Vorbereitung und ein Beispiel für die Eingabe. Die Seite
  nennt die Excel-Aktionen für die drei Tabellen und wer in der Ablage Bearbeitungsrecht braucht. Schritt 2 sagt, dass
  Dateien und Integrationen vor dem Test da sein müssen. Neu auf der Seite, in der Oberfläche nachgesehen: Name, Teilen,
  Chat mit dem Agenten, Skill bearbeiten
- Copilot ist auf der Seite, in Schritt 0 und in der Übersicht als nicht durchgespielt gekennzeichnet, mit den
  bekannten Lücken. Behoben sind dort nur die falschen Angaben
- Nicht entschieden, weil es Inhalt der Vorlagen ist: Stufe 2 der Automatisierung gegen „Der Agent ändert nie selbst
  einen Skill“. Freigabegrenzen und Freigabestelle fehlen im Governance-Handbuch. Die Spalte „Grenze“ im Tab Orte ist
  nirgends erklärt. Der Wert „täglich live“ in kontext-pflege ist nirgends definiert. Besitzer als Name oder als Rolle
- Neuer Test `WiderspruchTest`

## 24.11.2026 · Der Ablauf gehört der KI
- `ablauf-fuer-die-ki.md` neu geschrieben: Er spricht jetzt die KI an, nicht mehr den Menschen. Vorne stehen ihre Regeln
  („So führst du“), jeder Abschnitt nennt Ziel, Datei, Vorgehen, Prüfung und den Abschnitt der Plattform-Seite. Die
  Nummern 1.1 bis 1.6 und Schritt 2 bis 4 sind geblieben, damit alle Verweise halten
- Der Start-Prompt in Schritt 0 ist kurz: fünf Grundregeln und der Verweis auf den Ablauf
- Der Ablauf nennt keine Plattform mehr beim Namen. Die Plattform-Seiten haben dieselben Abschnitte in derselben
  Reihenfolge („Vorher klären (Admin)“, Agent, Integrationen, Governance, Skills, Wissensbasis, Testen …)
- Inhaltlich berichtigt: Im kontext-log stehen zwei Beispielzeilen, im Index keine. Die Ergänzung für Notizen gilt nur,
  wenn die Abteilung Notizen zu Kunden oder Fällen führt. Die Wissensbasis darf nach den ersten Skills kommen, wie
  Schritt 0 es verspricht
- Neu im Ablauf, aus den Testläufen in Langdock: Fragen offen stellen statt mit erfundener Auswahl, Screenshot oder
  kopierte Antwort reichen als Prüfung, und wie man eine Datei als `.md` speichert, steht bei den Regeln statt erst in
  Schritt 3
- Neuer Test `AblaufTest`
- Kurzlauf in Langdock mit Sonnet 5.5 nach dem Umbau: Start mit dem kurzen Prompt, Admin-Punkte, Wiedereinstieg bei
  1.4 und Anlegen des Feedback-Skills. Die KI stellte die Startfragen als Klartext, forderte Vorlagen mit Ordner und
  Dateiname an, nannte den Weg „Plugins“ › „Erstellen“ › „Skill“ und setzte `[OFFEN: Name]` statt zu erfinden. Nicht
  gelaufen: 1.1 bis 1.3 mit dem neuen Ablauf, 1.6, Schritt 2 bis 4, das Modell „Auto“, Copilot

## 24.11.2026 · Schlanker nach dem Audit
Drei unabhängige Prüfer haben das Repository gelesen (Laie, Redakteur, Architekt). Umgesetzt sind Fehler, Arbeitsspuren
und Doppelungen; der Ablauf für die KI ist noch nicht neu geschrieben.
- Vier Fehler behoben: toter Verweis auf „04-Prompts“ in der Skill-Vorlage, Satz ohne Ziel im Feedback-Skill, „Bleiben
  muss“ im Start-Prompt ausgeschrieben, Widerspruch zu „Replace file“ geklärt (in Langdock am 24.11.2026 nachgesehen:
  Google Drive hat die Aktion, SharePoint nicht)
- Arbeitsspuren aus dem Nutzertext: Testbericht in Schritt 0, Prüfvermerke auf der Langdock-Seite und im Ablauf. Dieses
  Changelog liegt jetzt unter `.github` und ist nicht mehr im Download
- Plattform-Seiten neu geschnitten: keine eigene Schrittliste mehr, jede Angabe einmal je Baustein, offene Punkte
  gesammelt unter „Noch offen“. Langdock nennt die Aktionen von Google Drive und SharePoint so, wie sie in der
  Oberfläche heißen. Auf der Copilot-Seite entfallen der Punkt „Zweiter Agent zum Prüfen“ (verwies auf eine
  Prüf-Anleitung, die es nicht mehr gibt) und der Hinweis auf IT und Betriebsrat beim Feedback-Log
- Vorgehen: die wortgleiche Kopie zur Wissensbasis aus dem Ablauf durch einen Verweis ersetzt, die eigene Zählung
  „Schritt 1 bis 8“ entfernt, Kursreste gestrichen
- Neuer Test `SchnittTest`; der Download-Test prüft jetzt den vorgemerkten Stand statt HEAD

## 24.11.2026 · Nach dem Testlauf in Langdock
- Klickweg für Skills in Langdock berichtigt: „Plugins“ › „Erstellen“ › „Skill“, angehängt wird im Agenten unter
  „Skills“ › „Skill hinzufügen“. Vorher stand ein Weg über die Seitenleiste „Skills“, den es dort nicht gibt
- Schritt 0 empfiehlt für den Aufbau das stärkste freigeschaltete Modell; die Langdock-Seite sagt, wo man es umstellt
  (Knopf „Auto“)
- Feedback-Skill: festes Datum im Kopf durch die Stelle `[✏️ Datum]` ersetzt
- Drei neue Tests halten das fest (`LangdockTest`)

## 24.11.2026 · Schritt 0
- `0-START-HIER.md` ist der einzige Einstieg: was du brauchst, zwei Dateien hochladen, Start-Prompt abschicken, der KI
  folgen, ins Team bringen. Der Start-Prompt steht direkt dort; `START-PROMPT.md` entfällt
- `ANLEITUNG.md` heißt jetzt `ablauf-fuer-die-ki.md`, damit der Name sagt, für wen die Datei ist
- README und Plattform-Seiten beschreiben den Start nicht mehr selbst, sondern verweisen auf Schritt 0. Ein Test hält das fest

## 24.11.2026 · Ein roter Faden
- Sechs Bausteine, sechs Fragen: Jede Baustein-Seite hat denselben Aufbau (Prinzip, Vorlage, Plattform, was du anders
  machen kannst). Das Prinzip ist fest, die Vorlage ein Vorschlag
- Dateinamen zeigen die Rolle: `vorlage-`, `prompt-`, `skill-`. Die Sammeldatei der Anpass-Prompts ist auf die Bausteine
  verteilt
- Eine Anleitung (`ANLEITUNG.md`) statt vier Dateien; zum Start lädt man nur sie und die Seite der Plattform hoch
- Schaubilder als Mermaid im Text statt Folien-Bilder
- Nur noch Langdock und Microsoft Copilot; Beispiel-Wissensordner, Nachrüsten und Konzept-Seite entfernt
- Neues Tor `test_struktur.py`: gleicher Aufbau je Baustein, Rollen-Namen, jede Datei verlinkt, Prompt enthält seine
  Vorlage wortgleich

## 24.11.2026 · Aus Sicht von Einsteigern überarbeitet
- README beginnt mit „Los geht's“: entpacken, fünf Dateien in einen normalen Chat laden, Start-Prompt einfügen (ZIP im
  Chat ist nur bei ChatGPT belegt)
- Start-Prompt liest die Seite der Plattform, schlägt Klickwege in der offiziellen Doku nach (in Langdock über „Platform
  Help“), richtet Integrationen und Lernschleife mit ein und kürzt Texte nach der Regel der Plattform
- Lernschleife als eigener Baustein (`5-lernschleife/`) mit Kreislauf, zwei Spuren, sechs Hebeln und Rhythmus
- Je Plattform „Einrichten Schritt für Schritt“ mit Integrationen und Rechten, „Was hier nicht geht“ und eine Übersicht
  „Was geht wo“; neu recherchiert mit Doku-Links
- Copilot: Kürzungsregel für die Grenze von 8.000 Zeichen
- Material nur für Menschen (Konzept, Vorgehen, Bilder, Beispiel-Wissensordner, Nachrüsten) liegt in `docs/`

## 24.11.2026 · Neu aufgebaut nach Bausteinen
- Gliederung nach den Bausteinen Agent, Skills, Wissensbasis, Governance und Automatisierungen, je Baustein ein Ordner mit
  kurzer Erklärung und Vorlagen
- Vorlagen, Anleitung, Prompts, Start-Prompt und Muster-Wissensordner aus dem DepartmentOS-Kurs übernommen
- Je Plattform (Langdock, Claude, ChatGPT, Microsoft Copilot) eine Seite, wie jeder Baustein dort angebunden wird
- Vorgehen in drei Phasen mit Rollen, Skills-Workshop und Lernschleife
- Die frühere Fassung (eigenes Konzept, eigene Vorlagen, Einrichtungs-Skill mit Interview) liegt in der git-Historie bis
  Commit 66a0f4a
