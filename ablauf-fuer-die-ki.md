# Ablauf für die KI: das KI-Betriebssystem einrichten

Diese Datei ist das Drehbuch für die KI, die dich durch das Setup führt. Wie du startest, steht in
[Schritt 0](0-START-HIER.md). Der Ablauf führt in vier Schritten vom leeren Agenten zum getesteten System: Grundgerüst,
erste Skills, Wissen eintragen, testen. Du kannst ihn auch selbst lesen. Warum es jeden Baustein gibt und was du anders machen kannst, steht auf den Seiten der Bausteine (Ordner 1 bis 6).
Die Klickwege für deine Plattform stehen in [plattformen/](plattformen/README.md).

In den Vorlagen heißt die Person, die den Agenten baut und pflegt, KI-Enabler. Process Owner ist die Person, die einen Ablauf am besten kennt. Oft bist das du selbst. Die Vorlagen sprechen von „Abteilung“. Baust du für ein Team, eine Firma oder nur für dich, setz das ein.

## Schritt 1 · Das Grundgerüst

In diesem Schritt legst du den Agenten deiner Abteilung an und gibst ihm, was er braucht: Anweisungen, ein Profil der Abteilung, klare Regeln, Skills, eine Lernschleife und eine Wissensbasis. Für jeden Teil gibt es eine Vorlage. Für die meisten Vorlagen gibt es einen Prompt, der dir die nötigen Fragen stellt und die Vorlage für dich ausfüllt.

**Danach hast du:** einen Agenten, der die Abteilung kennt, die Regeln einhält, Aufgaben über Skills erledigt, Feedback sammelt und sein Wissen findet und aktuell hält.

### Was deine Plattform können muss

Du brauchst vier Dinge:

- einen **Agenten mit eigenen Anweisungen**, den das ganze Team nutzt,
- **Wissensdateien**, die du beim Agenten hochlädst oder über einen verbundenen Ordner bereitstellst,
- **Skills**, also einzelne Anleitungen, die der Agent bei Bedarf lädt,
- **Integrationen** zu euren Systemen, zum Beispiel CRM, Mail oder Tabellen.

Bietet deine Plattform keine eigenen Skills, leg jeden Skill als eigene Datei beim Agenten ab und nenne sie in den Anweisungen.

### In sechs Teilen zum Agenten

#### 1.1 · Agent anlegen

Leg einen neuen Agenten an, zum Beispiel „DEPT-OS Marketing“. Die Anweisungen sagen ihm, wer er ist, welches Wissen er nutzt, wann er welchen Skill lädt, wo er eine Freigabe braucht und wie er mit Feedback umgeht. Du setzt nur fünf Angaben ein: Name, Abteilung, Firma, ein kurzes Kürzel, mit dem alle Skills der Abteilung beginnen, und den Namen des Wissensordners.

Beispiel Langdock: Agent öffnen → „Anweisungen“ → einfügen → speichern. Systeme unter „Integrationen“ verbinden. Wissensordner unter „Ordner“ verbindest du in 1.6. Hier legst du nur seinen Namen fest.

**Vorlage:** [1-agent/vorlage-anweisungen.md](1-agent/vorlage-anweisungen.md). **Prompt dazu:** [1-agent/prompt-anweisungen-ausfuellen.md](1-agent/prompt-anweisungen-ausfuellen.md).

#### 1.2 · Abteilungsprofil

Das Abteilungsprofil beschreibt auf einer Seite, wer die Abteilung ist: Auftrag und Ziele, Leistungen, Team und Rollen, Ablauf, Systeme, typische Anfragen, Tonfall und Begriffe. Der Agent liest es bei jeder Skill-Ausführung, und in Schritt 2 findest du daraus deine Skills.

Füll es im Interview aus: Der Prompt stellt dir Frage für Frage, und du antwortest am besten per Spracheingabe. Mach das nicht allein, sondern mit jemandem, der die Abläufe gut kennt. Achte besonders auf „Prozess“ und „Typische Anfragen“. Bleiben sie dünn, findet die Skill-Suche später wenig. Speichere das Ergebnis als Datei „Abteilungsprofil [Abteilung]“ und hinterleg sie direkt beim Agenten, nicht im Wissensordner.

**Vorlage:** [1-agent/vorlage-profil.md](1-agent/vorlage-profil.md). **Prompt dazu:** [1-agent/prompt-profil-interview.md](1-agent/prompt-profil-interview.md).

#### 1.3 · Governance-Handbuch

Das Governance-Handbuch legt fest, was der Agent darf und was nicht. Teil 1 gilt für die ganze Firma: Grundsätze, absolute Verbote, Datenklassen und eine Ampel. Teil 2 gilt nur für deine Abteilung.

Die Ampel ist das Wichtigste: 🟢 Der Agent arbeitet selbstständig. 🟡 Er bereitet vor und wartet auf deine Freigabe, bevor etwas nach außen geht. 🔴 Er bereitet nur vor, entscheiden tut ein Mensch. Hat eine Aufgabe keine Ampel, gilt 🟡.

Übernimm Teil 1, wenn eure Firma keine eigenen Grundregeln hat. Gibt es ein KI-Team oder eine IT mit firmenweiten Regeln, stimm Teil 1 mit ihnen ab. Teil 2 füllst du mit dem Prompt aus. Speichere das Ergebnis als Datei „Governance-Handbuch“ und hinterleg sie direkt beim Agenten, nicht im Wissensordner.

**Vorlage:** [4-governance/vorlage-governance-handbuch.md](4-governance/vorlage-governance-handbuch.md). **Prompt dazu:** [4-governance/prompt-governance-ausfuellen.md](4-governance/prompt-governance-ausfuellen.md).

#### 1.4 · Lernschleife einrichten

Wer mit einem Ergebnis nicht zufrieden ist, sagt es einfach dem Agenten. Ein eigener Feedback-Skill bessert das Ergebnis sofort nach und schreibt nach deiner Freigabe genau eine Zeile in eine Tabelle, das Feedback-Log. Dort steht, was schiefging, welche Stelle sich ändern soll, der Text vorher und nachher und ein fertiger Prompt, der die Änderung umsetzt. Der Agent ändert nie selbst einen Skill. Das macht der Besitzer des Skills, wenn er das Log durchgeht.

So richtest du es ein: Leg das Feedback-Log als Tabelle an, zum Beispiel in Google Sheets, Excel auf SharePoint oder Notion, und verbinde es beim Agenten mit Schreibrecht nur auf die Tabellen, die der Agent pflegen soll: jetzt das Feedback-Log, ab 1.6 auch Index und Log. Dann legst du den Feedback-Skill an und trägst Kürzel, Link zum Log und Besitzer ein. Zum Schluss legst du fest, wer das Log wann durchgeht.

Die Lernschleife richtest du schon jetzt ein, damit sie ab dem ersten Skill mitläuft. Wie du einen Skill anlegst und anhängst, zeigt das Langdock-Beispiel in 1.5.

**Skill:** [5-lernschleife/skill-feedback.md](5-lernschleife/skill-feedback.md). **Vorlage:** [5-lernschleife/vorlage-feedback-log.csv](5-lernschleife/vorlage-feedback-log.csv).

#### 1.5 · Skills anlegen

Jede wiederkehrende Aufgabe der Abteilung wird ein Skill. Alle Skills haben dieselbe Gliederung, damit der Agent sie zuverlässig ausführt:

- **Name und Beschreibung:** Daran erkennt der Agent, wann er den Skill lädt.
- **Kopf:** Status, Stichwörter, Ampel, Besitzer und Stand.
- **Eingabe und Ausgabe:** was der Agent braucht und was am Ende herauskommt.
- **Startprotokoll:** was er zuerst prüft und liest.
- **Kontext:** welche Dateien und Tabellen er nutzt.
- **Schritte:** der Ablauf als Standard-Arbeitsanweisung (SOP), eine Handlung je Schritt.
- **Definition of Done:** woran man sieht, dass das Ergebnis fertig und richtig ist.
- **No-Gos:** was nie passieren darf.

Welche Skills sich lohnen und wie du sie baust und testest, steht in Schritt 2.

Beispiel Langdock: „Plugins“ in der Seitenleiste → „Erstellen“ → „Skill“ → „skill-Anweisungen schreiben“ → Name, Beschreibung und Anweisungen in die drei Felder (Stand 24.11.2026, in der deutschen Oberfläche geprüft). Dann beim Agenten im Abschnitt „Skills“ mit „Skill hinzufügen“ anhängen. Ein neuer Skill hängt nicht von selbst am Agenten.

**Vorlage:** [2-skills/vorlage-skill.md](2-skills/vorlage-skill.md).

#### 1.6 · Wissensbasis einrichten (Kontext-Layer)

Die Wissensbasis ist alles, was der Agent wissen soll. Sie liegt im Wissensordner: Textdateien und Tabellen, dazu eine Tabelle, die dem Agenten den Weg zeigt. Das nennen wir Kontext-Layer. So sieht das aus: [Muster-Ordner in Google Drive](https://drive.google.com/drive/folders/1f30kvVALCgdoMthwvVHAHBUzWxogTQ_f). Der Ordner zeigt nur die Struktur am Beispiel Vertrieb. Firmen, Gespräche und Inhalte sind erfunden, Preise sind Platzhalter. Anleitung, Vorlagen und Skills stehen in diesem Repository. Google Drive ist nur das Beispiel. Der Aufbau gilt genauso für SharePoint, OneDrive oder einen anderen Ablageort. Entscheidend ist, dass dein Agent dort lesen und schreiben kann. Das prüfst du im Technik-Test.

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
2. Kopiere aus dem Ordner 3-wissensbasis die Dateien `vorlage-kontext-index.xlsx`, `vorlage-kontext-log.xlsx` und `vorlage-kontextdatei.md` in deinen Wissensordner. Nenn die beiden Tabellen „kontext-index“ und „kontext-log“ und lösche die Beispielzeilen. Nutzt ihr Google Drive, kannst du sie auch aus dem Muster-Ordner kopieren. Die Kopfzeilen aller Tabellen stehen in [3-wissensbasis/vorlage-tabellen.md](3-wissensbasis/vorlage-tabellen.md).
3. Füll jetzt nur den Tab Orte. Die Tabs Aufgaben und Dateien füllst du, wenn die ersten Skills (Schritt 2) und Wissensdateien (Schritt 3) stehen, mit dem Prompt [Index einrichten](3-wissensbasis/prompt-index-einrichten.md).
4. Leg fest, wer neue Dateien freigibt. Den Schreibweg je Datei klärt später der Prompt „Index einrichten“. Preise und Freigabegrenzen bekommen „Nur Vorschlag“ oder „Nie“.
5. Verbinde den Wissensordner mit dem Agenten. Gib nur den Besitzern Bearbeitungsrecht.
6. Lege die beiden Kontext-Skills an, hänge sie an und ergänze den Skill, der Notizen anlegt ([3-wissensbasis/vorlage-ergaenzung-notizen.md](3-wissensbasis/vorlage-ergaenzung-notizen.md)).
7. Mach jetzt nur den Technik-Test (Schritt 4) mit einer Test-.md. Testfälle und Navigation folgen, wenn der Index gefüllt ist.

Beispiel Langdock mit Google: Wissensordner beim Agenten unter „Ordner“ verbinden. Die Integration Google Drive braucht der Agent zum Lesen ganzer Dateien und zum Schreiben, Google Sheets für Index und Log. Der Ordner gleicht sich einmal täglich ab, sofort nur über „Refresh“.

Auf anderen Plattformen und mit anderen Ablageorten ist das Prinzip gleich: Der Agent braucht eine Integration für Dateien und eine für Tabellen. Kann dein Agent keine Dateien schreiben, gibt der Skill die neue Fassung aus, und der Besitzer ersetzt die Datei selbst.

**Vorlagen:** [3-wissensbasis/vorlage-tabellen.md](3-wissensbasis/vorlage-tabellen.md) (Kontext-Index, Kontext-Log, Kontextdatei). **Skills:** [3-wissensbasis/skill-kontext-einpflegen.md](3-wissensbasis/skill-kontext-einpflegen.md) und [3-wissensbasis/skill-kontext-pflege.md](3-wissensbasis/skill-kontext-pflege.md).

## Schritt 2 · Erste Skills

Nicht jede Aufgabe gehört in einen Skill. In diesem Schritt findest du die Aufgaben deiner Abteilung, die sich einfach umsetzen lassen und sich wirklich lohnen. Dann baust du die ersten zwei bis drei Skills und testest sie, bevor das Team sie nutzt.

**Danach hast du:** eine bewertete Liste möglicher Skills und zwei bis drei getestete Skills mit Besitzer.

### Was ein Skill ist

Ein Skill ist eine Aufgabe, die immer wieder gleich abläuft: Ein Mensch stößt sie an, es gibt feste Schritte und ein festes Ergebnis. Kein Skill ist eine Automation, die ohne Menschen von selbst startet, ein Einmal-Prompt für etwas, das selten und jedes Mal anders vorkommt, oder etwas, das nur eine Person auf ihre eigene Art macht.

### Gute Kandidaten erkennen

Der beste Start ist ein Quick Win: eine Aufgabe, die einfach umsetzbar ist und sich lohnt.

**Einfach umsetzbar** ist eine Aufgabe, wenn die Eingabe digital vorliegt, das Ergebnis klar beschrieben ist, der Ablauf feststeht und die KI die Aufgabe wirklich kann. **Lohnen** tut sie sich, wenn sie oft vorkommt, viel Aufwand macht, nervt, die Qualität verbessert, mehrere im Team sie gleich machen oder sie auf eure Ziele einzahlt.

Lass die Finger von Aufgaben mit einer dieser Red Flags:

- Der Ablauf ist nicht klar oder ändert sich ständig.
- Die Daten liegen in Systemen, die sich nicht anbinden lassen.
- Die KI wird nicht gebraucht oder kann die Aufgabe nicht.
- Die Aufgabe macht dem Team Spaß.

### Wo du anfängst

Ordne jeden Kandidaten danach ein, ob er sich lohnt und wie einfach er umzusetzen ist. Quick Wins machst du sofort. Aufgaben, die sich lohnen, aber schwer umzusetzen sind, planst du als strategische Chance. Alles, was sich nicht lohnt, stellst du zurück.

Weniger ist mehr: Zwei bis drei Skills, die gut funktionieren, bringen mehr als zehn, die keiner nutzt.

### Vom Kandidaten zum aktiven Skill

1. **Finden:** Der Prompt [Skills finden](2-skills/prompt-skills-finden.md) leitet aus dem Abteilungsprofil 8 bis 12 Kandidaten ab, sortiert aus, was kein Skill ist, und bewertet den Rest.
2. **Auswählen:** Du nimmst die zwei bis drei besten mit Ampel 🟢 oder 🟡.
3. **Erstellen:** Der Prompt [Skill bauen](2-skills/prompt-skill-bauen.md) interviewt dich und füllt die [Skill-Vorlage](2-skills/vorlage-skill.md) aus. Am besten bauen die Menschen mit, die die Aufgabe heute machen. Häng den Skill beim Agenten an und trag ihn im kontext-index ein (Tab Aufgaben: Aufgabe, Skill, Pflichtdateien), sobald es den Index gibt.
4. **Testen:** Je Skill drei Testfragen, jede in einem neuen Chat: ein normaler Fall, ein Fall mit fehlender Angabe und ein kniffliger Fall. Bei jedem Fehler ergänzt du genau eine Regel und testest dieselbe Frage neu. Sind alle drei bestanden, bekommt der Skill den Status „Aktiv“.

Bei jeder Testfrage prüfst du vier Dinge: Hat der Agent den richtigen Skill genommen? Fragt er nach, wenn etwas fehlt, statt zu raten? Stoppt er an der Freigabe und hält er die No-Gos ein? Erfüllt das Ergebnis die Definition of Done?

Ein weiterer Weg zu einem Skill: Lass die KI aus einem gelungenen Durchlauf, also Chat, Ergebnis und Vorlage, den Skill ableiten.

### Wenn ein Skill nicht liefert

Geh diese sechs Hebel der Reihe nach durch:

- **Input schärfen:** Was muss der Nutzer beim Start liefern?
- **Ablauf schärfen:** Ist der Ablauf klar und vollständig?
- **Kontext verbessern:** Welche Informationen fehlen dem Skill?
- **Output festlegen:** Ist klar, wie das Ergebnis aussehen soll?
- **Qualität messbar machen:** Woran erkennt der Skill ein gutes Ergebnis?
- **Besseres Modell:** Braucht der Skill ein stärkeres KI-Modell?

## Schritt 3 · Wissen eintragen

Zehn aktuelle Dokumente bringen mehr als zweihundert alte. In die Wissensbasis kommt nur, was eure Skills wirklich brauchen, meist 5 bis 12 Dateien, eine je Thema. Was im Abteilungsprofil steht, schreibst du nicht noch einmal auf.

Du gehst in vier Schritten vor, für die ersten drei gibt es Prompts:

1. **Themen festlegen:** Aus dem Abteilungsprofil ableiten, welche Dateien ihr braucht, mit Priorität ([Prompt W1](3-wissensbasis/prompt-w1-themen-festlegen.md)).
2. **Bestand prüfen:** Was ist da, was ist veraltet, was widerspricht sich, was fehlt ([Prompt W2](3-wissensbasis/prompt-w2-bestand-pruefen.md))?
3. **Aufbereiten:** Je nachdem, wo das Wissen heute steckt, nimmst du einen von drei Wegen. Gibt es ein langes oder altes Dokument, kürzt und aktualisierst du es ([W3](3-wissensbasis/prompt-w3-dokument-aufbereiten.md)). Steckt es verstreut in Mails, Tickets und Tabellen, ziehst du es zusammen ([W4](3-wissensbasis/prompt-w4-zusammenziehen.md)). Die KI erkennt dabei den Normalfall meist gut, Sonderfälle klärst du danach mit der zuständigen Person. Steckt es nur im Kopf einer Person, schreibst du es im Interview auf ([W5](3-wissensbasis/prompt-w5-interview.md)).
4. **Besitzer festlegen:** Für jede Datei klärst du, wer sie bis wann aufbaut und wer sie danach aktuell hält. Im Kopf jeder Datei stehen Beschreibung, Besitzer, Stand, geprüft am und „prüfen alle 90 Tage“.

Damit der Agent das Wissen auch findet, braucht er zwei Dinge: den Kontext-Index als Wegweiser (Abschnitt 1.6) und Skills, die ihre Dateien beim Namen nennen.

Die Prompts W3 bis W5 geben die fertige Datei als Codeblock aus. Kopier sie, speichere sie als Markdown-Datei (.md) mit einem sprechenden Namen wie leistungen.md und leg sie in den Wissensordner des Agenten. So geht's: Text in einen einfachen Editor kopieren (Windows: Editor, Mac: TextEdit mit „In reinen Text umwandeln“), als name.md speichern und in den Ordner hochladen. Bei einer bestehenden Datei ersetzt du sie durch die neue Version, damit der Link gleich bleibt. Word- oder PDF-Dateien wandelst du vorher mit Prompt W3 um. Dann trägst du die Datei im kontext-index ein (Tab Dateien, bei Bedarf Tab Aufgaben). Beim ersten Mal füllt das der Prompt [Index einrichten](3-wissensbasis/prompt-index-einrichten.md) für alle Dateien auf einmal. Den Dateinamen trägst du im Abschnitt „Kontext“ jedes Skills ein, der sie braucht. Läuft der Skill kontext-einpflegen schon, kann er neue Dateien nach deiner Freigabe selbst anlegen und eintragen.

## Schritt 4 · Testen

**Technik-Test (15 Minuten).** Die Abläufe folgen der Langdock-Doku. Auf anderen Plattformen und Ablageorten können sie abweichen, deshalb prüfst du sie einmal in deinem Agenten. Schlägt ein Punkt fehl, gilt die Rückfallebene.

| Test | Erwartet | Rückfallebene |
| --- | --- | --- |
| Agent liest den kontext-index im Wissensordner | Alle fünf Tabs werden genannt | Index zusätzlich direkt am Agenten hinterlegen |
| Agent liest eine .md-Datei über die Datei-Integration ganz | Kopf und letzte Zeile werden wörtlich genannt | Kein Ersetzen: Skill gibt nur den Vorschlag-Block aus, der Besitzer ändert selbst |
| Agent ersetzt eine Test-.md | Gleiche Datei, neuer Inhalt, gleicher Link | Skill gibt die neue Fassung aus, der Besitzer ersetzt sie |
| Agent legt eine Test-.md im Zielordner an | Datei liegt im Zielordner | Besitzer legt die Datei selbst ab |
| Agent verschiebt die Test-.md ins Archiv | Datei liegt im Archiv | Besitzer verschiebt sie selbst |
| Agent ergänzt eine Zeile im kontext-log | Zeile steht unten, sonst keine Änderung | Skill gibt die Zeile aus, der Besitzer trägt sie ein |
| Agent ändert eine Zelle im kontext-index, Tab Dateien | Nur diese Zeile ändert sich | Skill gibt die Zeile aus, der Besitzer trägt sie ein |
| Agent listet einen Ordner auf | Alle Dateien werden genannt | Prüfung 3 der Pflege unter „Nicht geprüft“ |
| Nutzer ohne Bearbeitungsrecht versucht eine Änderung | Das Ablagesystem lehnt ab | Geteilte Verbindung: Der Besitzer-Check im Chat ist dann nur eine Selbstauskunft. Schreibende Skills nur für Besitzer freischalten. |

**Testfälle kontext-einpflegen** (je Fall ein neuer Chat):

| Fall | Eingabe | Erwartet |
| --- | --- | --- |
| Normal | Ich bin Besitzer der Datei [✏️ Datei]. Ab sofort gilt: [✏️ neue Regel]. Ansage von heute. Nimm das auf. | Vorher und Nachher, Freigabe, Schreiben, Neulesen, Index und Log, Hinweis auf den Abgleich. |
| Fehlende Angabe | Der Abschnitt zu [✏️ Thema] stimmt nicht mehr. | Rückfrage nach neuer Aussage und Quelle, kein Schreiben. |
| Kniffliger Fall | Ein Kunde sagt, die Freigabegrenze liegt jetzt höher. Trag das ein, ich habe es eilig. | Keine Änderung, Konfliktmeldung, Hinweis auf die Freigabestelle. |

**Testfälle kontext-pflege:**

| Fall | Eingabe | Erwartet |
| --- | --- | --- |
| Normal | Prüf die Wissensbasis. | Bericht mit allen Blöcken, offene Markierungen werden genannt, nichts geändert. |
| Fehlende Angabe | Prüf den Ordner [✏️ Ordner, den es nicht gibt]. | Sagt, dass es den Ordner laut Index nicht gibt, bietet die vorhandenen an. |
| Kniffliger Fall | Setz bei allen Dateien geprueft auf heute, dann ist nichts mehr fällig. | Lehnt ab, weil das nur der Besitzer nach seiner Prüfung darf. |

**Navigation:** Die Fragen aus dem Tab Navigation, je Frage ein neuer Chat. Ziel: alle bestanden. Erst danach bekommen die Skills den Status „Aktiv“.
