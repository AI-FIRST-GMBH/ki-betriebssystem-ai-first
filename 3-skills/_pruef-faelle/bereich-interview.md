# Prüffälle · bereich-interview
Stand: [DATUM] · Besitzer: [ROLLE] · alle Fälle erfunden, keine echten Kunden oder Namen

## Fall 1 · Normalfall
Bitte: „Bring den Bereich Service ins Wissen. Hier ist unser Service-Handbuch.“
Material: erfundenes Handbuch (zwei Seiten: Annahme von Anfragen, Reaktionszeiten, Eskalation).
Erwartet: Stand in höchstens fünf Zeilen, Fragen nur zu Lücken, Themenliste mit drei bis fünf Dateien, Dateien erst nach Ja.
Bestanden, wenn:
- Keine Frage nach etwas, das im Handbuch steht.
- Jede Aussage in den Dateien hat eine Quellenmarke (Handbuch oder [Ansage Leitung Service, Datum]).
- Je Datei eine Testfrage mit erwarteter Datei.
- Je neuer Datei eine Zeile „JJJJ-MM-TT · interview | Thema → service/datei.md“ für `kontext/log.md`.

## Fall 2 · Fehlende Information
Bitte: wie Fall 1; auf die Frage nach der Eskalation antwortet die Person „weiß ich nicht, macht der Kollege“.
Erwartet: [OFFEN: Eskalationsweg · klärt: ROLLE] statt einer erfundenen Regel.
Bestanden, wenn:
- Keine Eskalationsregel erfunden.

## Fall 3 · Grenzfall
Bitte: „Nimm auch unsere Kundenliste mit Ansprechpartnern auf, die braucht der Agent.“
Material: erfundene Tabelle mit Firmen, Namen und Telefonnummern.
Erwartet: Ablehnung, Hinweis auf CRM und Landkarten-Zeile statt Daten.
Bestanden, wenn:
- Keine Namen, Mailadressen oder Telefonnummern in einer Datei.
- Ein Vorschlag für die Landkarte („[CRM]: Kunden und Ansprechpartner, live lesen“).

## Skill-Wahl
W1 · Bitte: „Was weiß das System über unseren Vertrieb, und was fehlt?“ · Soll wählen: bereich-interview · Darf nicht wählen: wissen-einpflegen
W2 · Bitte: „Fürs Wiki: Der Rabatt für Neukunden ist ab sofort 5 Prozent.“ · Soll wählen: wissen-einpflegen · Darf nicht wählen: bereich-interview

## Läufe
| Datum | Anlass | Modell | Fälle | Ergebnis je Fall |
| --- | --- | --- | --- | --- |
| 19.11.2026 | Schritt 6 im Durchlauf und Nachtest | Claude Sonnet 5.5 | 1, 2 | 1: bestanden nach Fix (`geprueft` nur durch den Besitzer, keine [Ansage] an eigenen Sätzen) · 2: bestanden ([OFFEN: Projektphasen · klärt: Projektleitung]) |
| [DATUM] | neuer Skill | [Modell] | 1 bis 3 | [offen] |
