# Schritt 1: Agent einrichten

In den Vorlagen heißt die Person, die den Agenten baut und pflegt, KI-Enabler. Process Owner ist die Person, die einen Ablauf am besten kennt. Oft bist das du selbst.

In diesem Kapitel legst du den Agenten deiner Abteilung an und gibst ihm, was er braucht: Anweisungen, ein Profil der Abteilung, klare Regeln, Skills, eine Lernschleife und eine Wissensbasis. Für jeden Teil gibt es eine Vorlage. Für die meisten Vorlagen gibt es einen Anpass-Prompt, der dir die nötigen Fragen stellt und die Vorlage für dich ausfüllt.

**Danach hast du:** einen Agenten, der die Abteilung kennt, die Regeln einhält, Aufgaben über Skills erledigt, Feedback sammelt und sein Wissen findet und aktuell hält.

## Was deine Plattform können muss

Du brauchst vier Dinge:

- einen **Agenten mit eigenen Anweisungen**, den das ganze Team nutzt,
- **Wissensdateien**, die du beim Agenten hochlädst oder über einen verbundenen Ordner bereitstellst,
- **Skills**, also einzelne Anleitungen, die der Agent bei Bedarf lädt,
- **Integrationen** zu euren Systemen, zum Beispiel CRM, Mail oder Tabellen.

Bietet deine Plattform keine eigenen Skills, leg jeden Skill als eigene Datei beim Agenten ab und nenne sie in den Anweisungen.

## In sechs Schritten zum Agenten

### 2.1 · Agent anlegen

Leg einen neuen Agenten an, zum Beispiel „DEPT-OS Marketing“. Die Anweisungen sagen ihm, wer er ist, welches Wissen er nutzt, wann er welchen Skill lädt, wo er eine Freigabe braucht und wie er mit Feedback umgeht. Du setzt nur fünf Angaben ein: Name, Abteilung, Firma, ein kurzes Kürzel, mit dem alle Skills der Abteilung beginnen, und den Namen des Wissensordners.

Beispiel Langdock: Agent öffnen → „Anweisungen“ → einfügen → speichern. Systeme unter „Integrationen“ verbinden. Wissensordner unter „Ordner“ verbindest du in 2.6. Hier legst du nur seinen Namen fest.

**Vorlagen:** [„Anweisungen des Agenten“](../1-agent/anweisungen-des-agenten.md) und der passende [Anpass-Prompt](../1-agent/anpass-prompts.md).

### 2.2 · Abteilungsprofil

Das Abteilungsprofil beschreibt auf einer Seite, wer die Abteilung ist: Auftrag und Ziele, Leistungen, Team und Rollen, Ablauf, Systeme, typische Anfragen, Tonfall und Begriffe. Der Agent liest es bei jeder Skill-Ausführung, und in schritt-2-erste-skills findest du daraus deine Skills.

Füll es im Interview aus: Der Anpass-Prompt stellt dir Frage für Frage, und du antwortest am besten per Spracheingabe. Mach das nicht allein, sondern mit jemandem, der die Abläufe gut kennt. Achte besonders auf „Prozess“ und „Typische Anfragen“. Bleiben sie dünn, findet die Skill-Suche später wenig. Speichere das Ergebnis als Datei „Abteilungsprofil [Abteilung]“ und hinterleg sie direkt beim Agenten, nicht im Wissensordner.

**Vorlagen:** [„Abteilungsprofil“](../1-agent/abteilungsprofil.md) und der passende [Anpass-Prompt](../1-agent/anpass-prompts.md).

### 2.3 · Governance-Handbuch

Das Governance-Handbuch legt fest, was der Agent darf und was nicht. Teil 1 gilt für die ganze Firma: Grundsätze, absolute Verbote, Datenklassen und eine Ampel. Teil 2 gilt nur für deine Abteilung.

Die Ampel ist das Wichtigste: 🟢 Der Agent arbeitet selbstständig. 🟡 Er bereitet vor und wartet auf deine Freigabe, bevor etwas nach außen geht. 🔴 Er bereitet nur vor, entscheiden tut ein Mensch. Hat eine Aufgabe keine Ampel, gilt 🟡.

Übernimm Teil 1, wenn eure Firma keine eigenen Grundregeln hat. Gibt es ein KI-Team oder eine IT mit firmenweiten Regeln, stimm Teil 1 mit ihnen ab. Teil 2 füllst du mit dem Anpass-Prompt aus. Speichere das Ergebnis als Datei „Governance-Handbuch“ und hinterleg sie direkt beim Agenten, nicht im Wissensordner.

**Vorlagen:** [„Governance-Handbuch“](../4-governance/governance-handbuch.md) und der passende [Anpass-Prompt](../1-agent/anpass-prompts.md).

### 2.4 · Lernschleife einrichten

Wer mit einem Ergebnis nicht zufrieden ist, sagt es einfach dem Agenten. Ein eigener Feedback-Skill bessert das Ergebnis sofort nach und schreibt nach deiner Freigabe genau eine Zeile in eine Tabelle, das Feedback-Log. Dort steht, was schiefging, welche Stelle sich ändern soll, der Text vorher und nachher und ein fertiger Prompt, der die Änderung umsetzt. Der Agent ändert nie selbst einen Skill. Das macht der Besitzer des Skills, wenn er das Log durchgeht.

So richtest du es ein: Leg das Feedback-Log als Tabelle an, zum Beispiel in Google Sheets, Excel auf SharePoint oder Notion, und verbinde es beim Agenten mit Schreibrecht nur auf die Tabellen, die der Agent pflegen soll: jetzt das Feedback-Log, ab 2.6 auch Index und Log. Dann legst du den Feedback-Skill an und trägst Kürzel, Link zum Log und Besitzer ein. Zum Schluss legst du fest, wer das Log wann durchgeht.

Die Lernschleife richtest du schon jetzt ein, damit sie ab dem ersten Skill mitläuft. Wie du einen Skill anlegst und anhängst, zeigt das Langdock-Beispiel in 2.5.

**Vorlagen:** [„Feedback-Skill“](../5-lernschleife/feedback-skill.md) und [„Feedback-Log“](../5-lernschleife/feedback-log.csv).

### 2.5 · Skills anlegen

Jede wiederkehrende Aufgabe der Abteilung wird ein Skill. Alle Skills haben dieselbe Gliederung, damit der Agent sie zuverlässig ausführt:

- **Name und Beschreibung:** Daran erkennt der Agent, wann er den Skill lädt.
- **Kopf:** Status, Stichwörter, Ampel, Besitzer und Stand.
- **Eingabe und Ausgabe:** was der Agent braucht und was am Ende herauskommt.
- **Startprotokoll:** was er zuerst prüft und liest.
- **Kontext:** welche Dateien und Tabellen er nutzt.
- **Schritte:** der Ablauf als Standard-Arbeitsanweisung (SOP), eine Handlung je Schritt.
- **Definition of Done:** woran man sieht, dass das Ergebnis fertig und richtig ist.
- **No-Gos:** was nie passieren darf.

Welche Skills sich lohnen und wie du sie baust und testest, steht in schritt-2-erste-skills.

Beispiel Langdock: „Skills“ in der Seitenleiste → „Skill hinzufügen“ → „Skill-Anweisungen schreiben“ → Name, Beschreibung und Anweisungen in die drei Felder (Stand 24.11.2026, siehe [tools/langdock.md](../tools/langdock.md)). Dann beim Agenten unter „Skills“ anhängen. Ein neuer Skill hängt nicht von selbst am Agenten.

**Vorlage:** [„Skill-Vorlage“](../2-skills/skill-vorlage.md).

### 2.6 · Wissensbasis einrichten (Kontext-Layer)

Die Wissensbasis ist alles, was der Agent wissen soll. Sie liegt im Wissensordner: Textdateien und Tabellen, dazu eine Tabelle, die dem Agenten den Weg zeigt. Das nennen wir Kontext-Layer. So sieht das aus: [Muster-Ordner](../docs/beispiel-wissensordner/) (dasselbe als [Ordner in Google Drive](https://drive.google.com/drive/folders/1f30kvVALCgdoMthwvVHAHBUzWxogTQ_f)). Der Ordner zeigt nur die Struktur am Beispiel Vertrieb. Firmen, Gespräche und Inhalte sind erfunden, Preise sind Platzhalter. Anleitung, Vorlagen und Skills stehen in diesem Repository. Google Drive ist nur das Beispiel. Der Aufbau gilt genauso für SharePoint, OneDrive oder einen anderen Ablageort. Entscheidend ist, dass dein Agent dort lesen und schreiben kann. Das prüfst du im Technik-Test.

| Ordner oder Datei | Was es ist |
| --- | --- |
| kontext-index | Der Wegweiser, immer die erste Datei. Tabs: Aufgaben, Dateien, Accounts, Orte, Navigation. |
| kontext-log | Eine Zeile je Änderung am Wissen. |
| vorlage-kontextdatei.md | Kopf und Aufbau für neue Dateien. |
| Vertrieb, Preise, Pipeline, Wettbewerberübersicht, Gesprächsnotizen | Das Wissen selbst: Textdateien (.md) mit Kopf und Tabellen. |
| _archiv | Überholte Dateien. Liegt neben dem Wissensordner und wird nicht mit dem Agenten verbunden. |

Öffne einmal „Vertrieb/einwand-faq.md“. Oben steht zwischen zwei Zeilen mit --- der Kopf: beschreibung (was gilt, wann lesen), besitzer (wer pflegt und freigibt), stand (letzte inhaltliche Änderung), geprueft (wann der Besitzer die ganze Datei geprüft hat), pruefen_alle und optional baut_auf (welche Dateien hier mitgelten). An jeder Aussage steht ihre Quelle, Lücken stehen als [OFFEN: ...] im Text, Abweichungen als [WIDERSPRUCH: ...]. Notizen zu Kunden oder Fällen haben nur beschreibung, besitzer und stand. Tabellen haben keinen Kopf, ihre Angaben stehen im Index.

Vier Bausteine reichen:

- **Wissensdateien:** eine Textdatei je Thema, oben ein Kopf mit Beschreibung, Besitzer und Datum, an jeder Aussage ihre Quelle.
- **kontext-index:** eine Tabelle, die der Agent immer zuerst liest. Sie sagt, welcher Skill und welche Datei zu einer Aufgabe gehören.
- **kontext-log:** eine Tabelle mit einer Zeile je Änderung am Wissen.
- **Zwei Skills:** „kontext-einpflegen“ trägt neues Wissen nach Freigabe ein, „kontext-pflege“ prüft, was veraltet ist.

Der Index ist bewusst eine Tabelle: Verbundene Textdateien liest der Agent meist nur abschnittsweise, Tabellen liest er ganz.

So richtest du es ein:

1. Leg einen Wissensordner an, zum Beispiel „DEPT-OS Marketing Wissen“, mit einem Unterordner je Bereich. Leg daneben einen Ordner „_archiv“ an, der nicht mit dem Agenten verbunden wird.
2. Kopiere „kontext-index“, „kontext-log“ und „vorlage-kontextdatei.md“ aus [3-wissensbasis/vorlagen/](../3-wissensbasis/vorlagen/) in deinen Wissensordner und lösche in den Tabellen die Beispielzeilen. Nutzt ihr Google Drive, kannst du sie auch aus dem Muster-Ordner in Google Drive kopieren. Die Kopfzeilen aller Tabellen stehen in [wissensbasis-vorlagen.md](../3-wissensbasis/wissensbasis-vorlagen.md).
3. Füll jetzt nur den Tab Orte. Die Tabs Aufgaben und Dateien füllst du, wenn die ersten Skills (schritt-2-erste-skills) und Wissensdateien (schritt-3-wissen-eintragen) stehen, mit dem Start-Prompt.
4. Leg fest, wer neue Dateien freigibt. Den Schreibweg je Datei klärt später der Start-Prompt. Preise und Freigabegrenzen bekommen „Nur Vorschlag“ oder „Nie“.
5. Verbinde den Wissensordner mit dem Agenten. Gib nur den Besitzern Bearbeitungsrecht.
6. Lege die beiden Kontext-Skills an, hänge sie an und ergänze den Skill, der Notizen anlegt ([Ergänzung für den Skill, der Notizen anlegt](../2-skills/ergaenzung-notizen-skill.md)).
7. Mach jetzt nur den Technik-Test mit einer Test-.md. Testfälle und Navigation folgen, wenn der Index gefüllt ist.

Beispiel Langdock mit Google: Wissensordner beim Agenten unter „Ordner“ verbinden. Die Integration Google Drive braucht der Agent zum Lesen ganzer Dateien und zum Schreiben, Google Sheets für Index und Log. Der Ordner gleicht sich einmal täglich ab, sofort nur über „Refresh“.

Auf anderen Plattformen und mit anderen Ablageorten ist das Prinzip gleich: Der Agent braucht eine Integration für Dateien und eine für Tabellen. Kann dein Agent keine Dateien schreiben, gibt der Skill die neue Fassung aus, und der Besitzer ersetzt die Datei selbst.

**Vorlagen:** [Vorlagen der Wissensbasis](../3-wissensbasis/wissensbasis-vorlagen.md) (Kontext-Index, Kontext-Log, Kontextdatei) und die beiden Kontext-Skills [kontext-einpflegen](../3-wissensbasis/kontext-einpflegen.md) und [kontext-pflege](../3-wissensbasis/kontext-pflege.md).

> Hast du schon einen Agenten: siehe [Wissensbasis nachrüsten](../docs/nachruesten/wissensbasis-nachruesten.md).

