# 6 · Logbuch: Was hat er getan?

Das Logbuch ist das Protokoll des Agenten. Nach jedem Skill-Lauf steht dort eine Zeile. So sieht jemand in einer Minute,
was das System getan hat, ohne einen einzigen Chat zu öffnen.

Das Logbuch ist nicht das Feedback-Log: Das Feedback-Log sammelt, was sich ändern soll. Das Logbuch hält fest, was
gelaufen ist. Änderungen am Wissen stehen im kontext-log der [Wissensbasis](../3-wissensbasis/README.md).

## Das Prinzip

- **Jeder Skill-Lauf endet mit einer Zeile.** Ergebnis in einem Satz, welcher Skill, ob erledigt oder fehlgeschlagen,
  und ein Link zum Ergebnis.
- **Keine Namen, keine Inhalte.** Das Logbuch sagt, dass etwas passiert ist, nicht was drinsteht. Kunden, Personen und
  Betreffe gehören nicht hinein.
- **Offenes wartet beim Ergebnis.** Was ein Mensch noch tun muss (freigeben, prüfen, senden), steht dort, wo das
  Ergebnis liegt. Das Logbuch ist kein Aufgabenzettel.
- **Fehler gehören hinein.** Bricht ein Lauf ab oder sperrt etwas einen Schritt, steht das als Fehler im Logbuch. Still
  scheitern darf nichts.

## Die Vorlage

| Datei | Wofür |
| --- | --- |
| [vorlage-logbuch.csv](vorlage-logbuch.csv) | die Kopfzeile des Logbuchs mit sechs Spalten: Datum, Ergebnis, Typ, Skill, Status, Link. Leg sie als Tabelle an |

Die Werte, die der Agent einträgt:

- **Ergebnis:** ein Satz, ohne Namen von Kunden oder Personen. Ließ der Prüfer Punkte offen, steht dort „Prüfer offen:
  2 Punkte“.
- **Typ:** Arbeit (ein normaler Lauf), Fehler (eine Sperre oder ein Abbruch hat einen Schritt verhindert), Audit (ein
  Lauf, der nur prüft, zum Beispiel kontext-audit), Kontext-Hinweis (dem Agenten ist ein Fakt aufgefallen, der im
  Wissen fehlt oder ihm widerspricht).
- **Status:** erledigt oder fehlgeschlagen.

Die Regel dazu steht in den [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md), Abschnitt „Logbuch“.
Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.8.

## Auf deiner Plattform

Wie das auf deiner Plattform geht, klärt die KI mit dir und trägt es in die Übersetzungstabelle deines Projektplans ein
([SKILL.md](../SKILL.md)). Für diesen Baustein klärt sie:

- Kann der Agent nach jedem Lauf eine Zeile in eine Tabelle schreiben, und braucht die Tabelle dafür ein bestimmtes
  Format?
- Wer braucht Bearbeitungsrecht am Logbuch? Arbeitet jede Person mit ihrem eigenen Konto, jede, die mit dem Agenten
  arbeitet.

**Rückfallebene:** Der Agent gibt die Zeile am Ende des Laufs aus, und die Person fügt sie ein.

## Was du anders machen kannst

- **Ort:** Das Logbuch kann auch in Notion oder einer SharePoint-Liste liegen. Wichtig ist nur, dass der Agent eine
  Zeile anfügen kann.
- **Kann der Agent nicht schreiben:** Er gibt die fertige Zeile am Ende des Laufs aus, und die Person fügt sie ein.
- **Später starten:** Arbeitet erst eine Person mit dem Agenten, kann das Logbuch warten. Spätestens wenn das Team
  dazukommt, gehört es dazu.
- **Wer liest:** Unser Vorschlag: Alle legen Zeilen an, lesen tut die Person, die den Agenten verantwortet.
- **Bleiben muss:** Jeder Skill-Lauf endet mit einer Zeile im Logbuch: Ergebnis, Skill, Status, Link. Keine Namen, keine
  Inhalte.
