# Vorgehen: vom Test in den Alltag

So bringst du das KI-Betriebssystem in eine echte Abteilung oder Firma. Wie du die einzelnen Bausteine aufsetzt, steht in
[Schritt 0](0-START-HIER.md) und in den Ordnern der Bausteine. Hier geht es um den Weg drumherum: wer mitmacht, in welcher
Reihenfolge und wie es danach weiterläuft.

Du hast den Agenten gebaut und getestet. Jetzt bringst du ihn ins Team, in drei Phasen: Du gewinnst Führung und Team, ihr baut ihn gemeinsam aus, und dann läuft er im Alltag.

**Danach hast du:** einen Plan für deine Pilot-Abteilung mit deinen nächsten drei Schritten.

**Der wichtigste Satz:** Gut genug zum Starten schlägt den perfekten Plan. Plane die nächsten zwei, drei Schritte konkret und fang an.

Unser Vorschlag für den Zeitrahmen: Vorbereitung in ein bis zwei Wochen, Ausbau in zwei bis vier Wochen, danach läuft Phase 3 dauerhaft.

| Phase | Ziel | Was dazugehört |
| --- | --- | --- |
| 1 · Vorbereitung | Die Abteilung passt, Führung und Team sind an Bord | Abteilung qualifizieren · Führung und Team gewinnen |
| 2 · Ausbau mit dem Team | Aus deinem ersten Agenten wird der Agent des Teams | Abteilungsprofil · Schlanke Wissensbasis · Skills-Workshop |
| 3 · Nutzung und Verbesserung | Das Team nutzt ihn, jedes Feedback macht ihn besser | Nutzen und Feedback · Wissen und Skills ausbauen · Schrittweise automatisieren |

## Phase 1 · Vorbereitung

Ziel: Die Abteilung passt, und Führung und Team sind an Bord.

### Abteilung qualifizieren

Prüf zuerst vier Grundlagen und gib jeder eine Ampel (🟢 steht, 🟡 teilweise, 🔴 fehlt):

- Es gibt eine **KI-Plattform mit Agent-Funktion**, die das ganze Team nutzen kann.
- Das **Wissen**, das die Abteilung jede Woche braucht, liegt aktuell und schriftlich an einem Ort.
- Die **Abläufe** sind klar: Jemand kann die drei häufigsten Aufgaben Schritt für Schritt beschreiben und sagen, woran man ein gutes Ergebnis erkennt.
- Die wichtigsten **Systeme** sind über Konnektoren erreichbar.

Prüf dann, ob die Abteilung bereit ist (Abschnitt „Wann eine Abteilung bereit ist“ unten), und entscheide: starten, erst klären oder eine andere Abteilung nehmen. Zwei Dinge müssen stehen, bevor ihr im Team startet: Die Abteilungsleitung unterstützt den Pilot, und die Plattform ist da. Alles andere zieht ihr im Ausbau nach. Für jeden offenen Punkt schreibst du auf, wer ihn bis wann klärt.

Starte am besten mit einer Abteilung, die schon motiviert ist. Ein funktionierender Pilot wird zur Vorlage für alle weiteren.

### Führung und Team gewinnen

Ohne Mandat und feste Zeit bleibt das KI-Betriebssystem ein Nebenprojekt einer einzelnen Person. Ob es klappt, entscheidet sich an Rollen und Verantwortung, nicht am Tool. Dein Pilot braucht vier Rollen:

- **Führungskraft:** gibt Mandat, Budget, Zeit und Rückendeckung und arbeitet selbst mit dem Agenten.
- **KI-Enabler:** baut und pflegt den Agenten, findet mit dem Team neue Skills, achtet auf ihre Qualität und geht das Feedback-Log durch. Braucht feste Zeit pro Woche.
- **Process Owner:** bringt das Wissen über die Abläufe ein, testet Skills und gibt Feedback. Am besten je wichtigem Ablauf eine Person.
- **Pilot-Nutzer:** zwei bis drei Personen, die den Agenten täglich nutzen und Feedback geben.

Gibt es ein KI-Team oder eine IT, kläre dort eine Ansprechperson für Plattform, Zugänge und firmenweite Regeln.

Für das Gespräch mit der Führungskraft reichen 30 Minuten. Zeig zuerst deinen Agenten mit einem echten Skill an einer echten Aufgabe der Abteilung. Klärt dann, welche zwei bis drei Aufgaben der Agent zuerst übernimmt und woran ihr merkt, dass es hilft. Sag, was du brauchst: Mandat, feste Zeit für KI-Enabler und Process Owner, Pilot-Nutzer und Zugänge. Zum Schluss vereinbart ihr Zeitraum, Rollen und einen Termin für den Skills-Workshop.

## Phase 2 · Ausbau mit dem Team

Ziel: Aus deinem ersten Agenten wird der Agent des Teams.

### Abteilungsprofil

Hast du das [Abteilungsprofil](1-agent/vorlage-profil.md) noch nicht mit dem Process Owner gemacht, hol das jetzt nach. Den Prompt dazu findest du in [1-agent/prompt-profil-interview.md](1-agent/prompt-profil-interview.md).

### Schlanke Wissensbasis

Zehn aktuelle Dokumente bringen mehr als zweihundert alte. In die Wissensbasis kommt nur, was eure Skills wirklich brauchen, meist 5 bis 12 Dateien, eine je Thema. Wie du sie aufbaust, steht im [Ablauf](ablauf-fuer-die-ki.md), Schritt 3. Für das Team zählt dabei vor allem eins: Jede Datei hat einen Besitzer, der sie aktuell hält.

### Skills-Workshop mit dem Team

Im Skills-Workshop baut das Team gemeinsam zwei bis drei Skills. Deinen ersten Skill zeigst du als Beispiel. Gleichzeitig ist das der Start des KI-Betriebssystems im Team. Plane einen halben bis ganzen Tag ein, damit die Skills getestet und optimiert sind, wenn ihr auseinandergeht. Zum Beispiel so:

- **10 Minuten:** Ziel erklären und den Agenten mit einem Skill an einer echten Aufgabe zeigen.
- **20 Minuten:** die Kandidaten aus dem Prompt „Skills finden“ gemeinsam durchgehen, das Team ergänzt und korrigiert die Vorschläge.
- **10 Minuten:** zwei bis drei Kandidaten auswählen, die sich lohnen und einfach umzusetzen sind.
- **Danach in Paaren:** je einen Skill erstellen, Process Owner und KI-Enabler zusammen.
- **Danach gemeinsam:** Skills beim Agenten anhängen, in Tab Aufgaben eintragen, mit je drei Testfragen testen und in etwa drei Schleifen verbessern.
- **5 Minuten:** Besitzer je Skill festlegen und den nächsten Termin vereinbaren.

Die Prompts dafür: [Skills finden](2-skills/prompt-skills-finden.md) und [Skill bauen](2-skills/prompt-skill-bauen.md).

## Phase 3 · Nutzung und Verbesserung

Ziel: Das Team nutzt den Agenten im Alltag, und jedes Feedback macht ihn besser.

### Nutzen und Feedback geben

Das Team nutzt den Agenten für echte Aufgaben. Was nicht passt, sagt es dem Agenten, und der Feedback-Skill trägt es ins Feedback-Log ein ([Feedback-Skill](6-lernschleife/README.md)). Für alles, was nicht in den Chat passt, gibt es einen zweiten Kanal, zum Beispiel fünf Minuten im Team-Meeting. Wichtig ist ein fester Termin, an dem der KI-Enabler das Log durchgeht und die Besitzer die Einträge übernehmen. Unser Vorschlag: in den ersten Wochen wöchentlich 30 Minuten, danach monatlich.

### Wissen und Skills ausbauen

Neue Skills findest du mit dem Prompt „Skills finden“, etwa einmal im Quartal oder immer dann, wenn jemand sagt: „Das mache ich jede Woche.“ Jede Wissensdatei hat einen Besitzer und wird regelmäßig geprüft: Der Skill kontext-audit zeigt, was überfällig ist oder sich widerspricht, und der Skill kontext-einpflegen trägt neues Wissen nach Freigabe ein. Unser Vorschlag: Das Audit läuft einmal im Monat im Log-Termin mit. Was im Alltag neu entsteht, markiert das Team mit „Fürs Wiki“, etwa in Meeting-Notizen oder im Team-Kanal. Der Skill kontext-ernte sammelt es regelmäßig ein und legt den Besitzern Vorschläge vor ([Lernschleife](6-lernschleife/README.md)). Liefert ein Skill nicht, gehst du die sechs Hebel aus Schritt 2 im [Ablauf](ablauf-fuer-die-ki.md) durch.

### Schrittweise automatisieren

Automatisiert wird erst, was von Hand viele Male zuverlässig gelaufen ist. Die drei Stufen dahin stehen bei den [Automatisierungen](7-automatisierungen/README.md).

## Wann eine Abteilung bereit ist

Ein gewachsenes Unternehmen baut das Betriebssystem am besten nicht für die ganze Firma auf einmal, sondern Abteilung für
Abteilung. Dort kommen Wissen, Regeln und Verantwortung ganz natürlich zusammen. Eine Abteilung ist ein guter Start, wenn
möglichst viele dieser Punkte zutreffen:

- Das Team arbeitet schon selbstverständlich mit KI.
- Die Abteilungsleitung will den Pilot und unterstützt ihn.
- Das Wissen der Abteilung ist aufgeschrieben und für KI erreichbar.
- Die Abteilung arbeitet mit Cloud-Systemen, die sich anbinden lassen (über Schnittstellen wie APIs oder MCP-Server).
- Die Abläufe sind klar, am besten aufgeschrieben.
- Mehrere Personen haben dieselbe Rolle. Dann lohnt sich jeder Skill mehrfach.

Nicht alles muss am Anfang stehen.

## Typische Stolpersteine

- **Die Skill-Suche findet nichts Brauchbares:** Meist ist das Abteilungsprofil bei Prozess und typischen Anfragen zu dünn. Füll es im Interview mit einem Process Owner aus.
- **Viele Skills, keiner richtig getestet:** Lieber zwei bis drei Skills mit je drei Testfragen, dann erst der nächste.
- **Ein neuer Skill wirkt nicht:** Prüf, ob er beim Agenten angehängt ist. Auf manchen Plattformen passiert das nicht von selbst.
- **Die Ergebnisse schwanken:** Geh die sechs Hebel durch und prüf, welches KI-Modell der Agent nutzt.
- **Verbesserungen bleiben liegen:** Jeder Skill braucht einen Besitzer, und das Feedback-Log einen festen Termin.
- **Ein Zugang fehlt:** Starte mit Dateien und dem Wissensordner und kläre die Anbindung parallel mit der IT.
- **Der Agent nennt alte Inhalte:** Der Wissensordner gleicht sich nicht sofort ab. Je nach Plattform geschieht das nur in Abständen. Frag die KI deiner Plattform, wie du ihn sofort anstößt.
- **Der Agent findet eine Datei nicht:** Prüf, ob sie im kontext-index steht und ihre Beschreibung sagt, wann man sie liest. Dann die Testfragen im Tab Navigation neu laufen lassen.

## Auf weitere Abteilungen übertragen

Dein Pilot ist die Vorlage für die nächste Abteilung. Vieles übernimmst du direkt: die Anweisungen des Agenten (nur Name, Abteilung, Kürzel und Wissensordner ändern), Teil 1 des Governance-Handbuchs, die Skill-Vorlage mit ihren Prompts, Feedback-Skill und Feedback-Log, Prüfer-Skill und Logbuch, die Konnektoren-Liste als Ausgangspunkt, die Kontext-Skills und den Aufbau des kontext-index, das Rollenmodell und dieses Repository. Neu baut jede Abteilung ihr Abteilungsprofil, Teil 2 des Governance-Handbuchs, ihre Wissensbasis und ihre Skills und besetzt die Rollen. Am besten begleitet der KI-Enabler aus dem Pilot die nächste Abteilung durch den Aufbau.
