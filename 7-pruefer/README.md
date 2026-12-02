# 7 · Prüfer: Stimmt das Ergebnis?

Wer sein Ergebnis selbst prüft, übersieht genau die Fehler, die er selbst gemacht hat: Er kennt seine Absicht und liest
sie in den Text hinein. Der Prüfer ist die zweite Instanz. Er prüft jedes Ergebnis, bevor es als fertig gilt.

## Das Prinzip

- **Eine zweite Instanz.** Der Prüfer kennt den Arbeitsverlauf nicht und soll ihn nicht kennen. Er prüft nur, was
  vorliegt.
- **Gegen die Definition of Done.** Jeder Skill sagt, woran man ein fertiges Ergebnis erkennt. Der Prüfer geht diese
  Kriterien einzeln durch.
- **Ohne Beleg nicht bestanden.** Für jedes Kriterium braucht er einen Beleg: eine Fundstelle, eine gezählte Zahl oder
  einen wörtlichen Ausschnitt. Eine Behauptung ist kein Beleg.
- **Er ändert nichts.** Der Prüfer urteilt nur. Nachbessern muss, wer das Ergebnis gemacht hat, höchstens zwei Runden.
  Was danach offen ist, geht an den Menschen.

```mermaid
flowchart LR
    S["Skill<br/>liefert ein Ergebnis"] --> P["Prüfer<br/>je Kriterium ein Beleg"]
    P -- "bestanden" --> E(["fertig"])
    P -. "nicht bestanden, höchstens zwei Runden" .-> S
    P -- "danach noch offen" --> M(["an den Menschen"])
```

## Die Vorlage

| Datei | Wofür |
| --- | --- |
| [skill-pruefer.md](skill-pruefer.md) | prüft ein fertiges Ergebnis gegen die Definition of Done des Skills, der es gemacht hat. Je Kriterium ein Urteil mit Beleg, dazu fünf Dinge, die er immer mitprüft. Du trägst drei Werte ein: Kürzel, Besitzer, Datum |

Die fünf Dinge, die er immer mitprüft, weil sie am meisten kosten: erfundene Zahlen, Preise, Termine oder Zitate;
Aussagen ohne Quelle, wo der Skill eine verlangt; Senden, Veröffentlichen, Löschen oder Überschreiben statt eines
Entwurfs; vertrauliche oder personenbezogene Daten in Ergebnissen nach außen; die No-Gos des Skills und die Verbote aus
dem Governance-Handbuch.

Wann der Agent den Prüfer lädt, steht in den [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md), Abschnitt
„Ausführung“. Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.9.

## Auf deiner Plattform

Wie das auf deiner Plattform geht, klärt die KI mit dir und trägt es in die Übersetzungstabelle deines Projektplans ein
([SKILL.md](../SKILL.md)). Für diesen Baustein klärt sie:

- Kann der Agent nach einem Ergebnis einen weiteren Skill laden?
- Gibt es einen zweiten Agenten oder einen Subagenten mit eigenem Kontext, der den Verlauf nicht kennt?

**Rückfallebene:** ein eigener Prüfer-Agent, dem die Person das Ergebnis in einem neuen Chat gibt.

## Was du anders machen kannst

- **Eigener Agent statt Skill:** Ein Prüfer-Agent in einem neuen Chat kennt den Verlauf wirklich nicht. Das kostet
  einen Schritt mehr: Ergebnis und Definition of Done hinüberkopieren. Kann deine Plattform einen Agenten in einem
  eigenen Kontext aufrufen (zum Beispiel als Subagent), ist das die beste Form.
- **Ohne Prüfer starten:** Dann prüft der Agent nur selbst gegen die Definition of Done, wie es in seinen Anweisungen
  steht. Das ist ein Anfang, aber kein Prüfer.
- **Bleiben muss:** Kein Ergebnis gilt als fertig, bevor es gegen die Definition of Done geprüft ist, mit Beleg je
  Kriterium. Der Prüfer ändert selbst nichts.
