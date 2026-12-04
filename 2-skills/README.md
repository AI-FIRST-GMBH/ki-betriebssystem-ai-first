# 2 · Skills: Wie läuft eine Aufgabe ab?

Ein Skill ist die Anleitung für eine Aufgabe, die immer wieder gleich abläuft: Ein Mensch stößt sie an, es gibt feste
Schritte und ein festes Ergebnis. Zum Beispiel ein Angebot schreiben oder eine Support-Anfrage beantworten.

Zu jedem Skill gehört seine Prüfung: Er sagt, woran man ein fertiges Ergebnis erkennt, und ein Prüfer prüft das
Ergebnis dagegen, bevor es als fertig gilt.

## Das Prinzip

- **Ein Skill je wiederkehrender Aufgabe.** Kein Skill ist: eine Automation, die von selbst startet, ein Prompt für etwas
  Einmaliges, oder etwas, das nur eine Person auf ihre eigene Art macht.
- **Alle Skills haben dieselbe Gliederung:** Eingabe, Ausgabe, Startprotokoll, Kontext, Schritte, Definition of Done,
  No-Gos. So führt der Agent sie verlässlich aus, und jeder im Team kann sie lesen.
- **Weniger ist mehr.** Zwei bis drei getestete Skills bringen mehr als zehn, die keiner nutzt. Fang mit Quick Wins an:
  einfach umzusetzen und lohnend.
- **Kein Skill ohne Test und ohne Besitzer.** Drei Testfragen, jede in einem neuen Chat: ein normaler Fall, ein Fall mit
  fehlender Angabe, ein kniffliger Fall. Erst dann ist er aktiv.

```mermaid
flowchart LR
    P["Profil"] --> F["Finden<br/>8 bis 12 Kandidaten"] --> A["Auswählen<br/>2 bis 3 Quick Wins"] --> B["Bauen<br/>im Interview"] --> T["Testen<br/>3 Testfragen"] --> K(["Aktiv"])
    T -. "Fehler: eine Regel ergänzen" .-> B
```

### Der Prüfer: Stimmt das Ergebnis?

Wer sein Ergebnis selbst prüft, übersieht genau die Fehler, die er selbst gemacht hat: Er kennt seine Absicht und liest
sie in den Text hinein. Der Prüfer ist die zweite Instanz. Er prüft jedes Ergebnis eines Skills, bevor es als fertig
gilt.

- **Eine zweite Instanz.** Der Prüfer kennt den Arbeitsverlauf nicht und soll ihn nicht kennen. Er prüft nur, was
  vorliegt.
- **Gegen die Definition of Done.** Jeder Skill sagt, woran man ein fertiges Ergebnis erkennt. Der Prüfer geht diese
  Kriterien einzeln durch.
- **Ohne Beleg nicht bestanden.** Für jedes Kriterium braucht er einen Beleg: eine Fundstelle, eine gezählte Zahl oder
  einen wörtlichen Ausschnitt. Eine Behauptung ist kein Beleg.
- **Er ändert nichts.** Der Prüfer urteilt nur. Nachbessern muss, wer das Ergebnis gemacht hat, höchstens zwei Runden.
  Was danach offen ist, geht an den Menschen. Fehlt ihm nur ein Zugang, zum Beispiel zu einer vertraulichen Tabelle,
  lautet sein Urteil „offen für den Menschen“, und nachgebessert wird nicht.

```mermaid
flowchart LR
    S["Skill<br/>liefert ein Ergebnis"] --> P["Prüfer<br/>je Kriterium ein Beleg"]
    P -- "bestanden" --> E(["fertig"])
    P -. "nicht bestanden, höchstens zwei Runden" .-> S
    P -- "danach noch offen" --> M(["an den Menschen"])
    P -- "offen für den Menschen<br/>(fehlender Zugang)" --> M
```

## Die Vorlage

| Datei | Wofür |
| --- | --- |
| [prompt-skills-finden.md](prompt-skills-finden.md) | leitet aus dem Profil 8 bis 12 Kandidaten ab, sortiert aus, was kein Skill ist, und bewertet den Rest |
| [prompt-skill-bauen.md](prompt-skill-bauen.md) | interviewt dich zu einer Aufgabe und gibt den fertigen Skill aus |
| [vorlage-skill.md](vorlage-skill.md) | die Gliederung zum Nachlesen, oder wenn du einen Skill von Hand schreibst |
| [skill-pruefer.md](skill-pruefer.md) | prüft ein fertiges Ergebnis gegen die Definition of Done des Skills, der es gemacht hat. Je Kriterium ein Urteil mit Beleg, dazu fünf Dinge, die er immer mitprüft. Du trägst drei Werte ein: Kürzel, Besitzer, Datum |

Die fünf Dinge, die der Prüfer immer mitprüft, weil sie am meisten kosten: erfundene Zahlen, Preise, Termine oder
Zitate; Aussagen ohne Quelle, wo der Skill eine verlangt; Senden, Veröffentlichen, Löschen oder Überschreiben statt
eines Entwurfs; vertrauliche oder personenbezogene Daten in Ergebnissen nach außen; die No-Gos des Skills und die
Verbote aus dem Governance-Handbuch.

Wann der Agent den Prüfer lädt, steht in den [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md), Abschnitt
„Ausführung“.

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.5 und Schritt 2, den Prüfer in Abschnitt 1.9.

## Auf deiner Plattform

Wie das auf deiner Plattform geht, klärt die KI mit dir und trägt es in die Übersetzungstabelle deines Projektplans ein
([SKILL.md](../SKILL.md)). Für diesen Baustein klärt sie:

- Kennt die Plattform eigene Skills, und wie legst du einen an?
- Hängt ein neuer Skill von selbst am Agenten, oder musst du ihn anhängen?
- Welche Grenzen gelten: Länge von Name, Beschreibung und Anweisungen, Zahl der Skills je Person oder Agent?
- Kann der Agent nach einem Ergebnis einen weiteren Skill laden, zum Beispiel den Prüfer?
- Gibt es einen zweiten Agenten oder einen Subagenten mit eigenem Kontext, der den Verlauf nicht kennt?

**Rückfallebene:** Kennt die Plattform keine Skills, wird jeder Skill eine eigene Datei beim Agenten, und die
Anweisungen nennen sie beim Namen. Für den Prüfer: ein eigener Prüfer-Agent, dem die Person das Ergebnis in einem neuen
Chat gibt.

## Was du anders machen kannst

- **Plattform ohne Skill-Funktion:** Leg jeden Skill als eigene Datei am Agenten ab und nenne sie in den Anweisungen.
- **Skill ableiten statt bauen:** Lass die KI aus einem gelungenen Durchlauf (Chat, Ergebnis, Vorlage) den Skill
  schreiben.
- **Abschnitt „Zusatz“** nimmst du nur, wenn der Skill Prüfregeln oder Definitionen braucht.
- **Eigener Agent statt Prüfer-Skill:** Ein Prüfer-Agent in einem neuen Chat kennt den Verlauf wirklich nicht. Das
  kostet einen Schritt mehr: Ergebnis und Definition of Done hinüberkopieren. Kann deine Plattform einen Agenten in
  einem eigenen Kontext aufrufen (zum Beispiel als Subagent), ist das die beste Form.
- **Ohne Prüfer starten:** Dann prüft der Agent nur selbst gegen die Definition of Done, wie es in seinen Anweisungen
  steht. Das ist ein Anfang, aber kein Prüfer.
- **Bleiben muss:** die Gliederung und der Name mit eurem Kürzel (`[kürzel]-os-…`). Der Agent nutzt nur Skills mit
  diesem Präfix. Kein Ergebnis gilt als fertig, bevor es gegen die Definition of Done geprüft ist, mit Beleg je
  Kriterium. Der Prüfer ändert selbst nichts.
