# Logbuch einrichten · [FIRMENNAME]
Ort: [LISTE ODER TABELLE, z. B. eine Liste im Team-Tool] · Besitzer: [ROLLE] · Wer liest: [ROLLE(N)]
Der Agent legt am Ende jeder Aufgabe einen Eintrag an. Löschen kann er nicht.

<!--
Ausfüllhilfe (diesen Block nach dem Ausfüllen löschen):
- Das Logbuch ist ein Index: was, wann, welcher Skill, Link. Keine Inhalte, keine Namen, keine Aufgabenliste.
- Es liegt NICHT in der Wissensbasis, sondern in einem Tool mit Rechten (Liste, Tabelle).
- Der Agent darf dort nur anlegen. Ändern und Löschen sind im Tool gesperrt.
- Ausgewertet wird je Skill, nie je Person. Klärt das vorher mit Datenschutz und Betriebsrat.
-->

## Felder
| Feld | Inhalt | Werte |
| --- | --- | --- |
| Titel | ein Satz Ergebnis, ohne Namen, Kunden, Betreff | z. B. „Angebotsentwurf für Anfrage angelegt“ |
| Datum | wann | automatisch |
| Typ | Art des Eintrags | Arbeit · Fehler · Kontext-Hinweis · Audit |
| Skill | welcher Skill lief | Name genau wie der Skill · „kein Skill“ |
| Status | wie es ausging | erledigt · fehlgeschlagen |
| Link | wo das Ergebnis liegt | Entwurf, Seite, Änderungsvorschlag |
| Lernschleife | nur, wenn eine Korrektur eingeordnet wurde | „<Muster> → übernommen / abgelehnt / einmalig“ |

## Pflege
- Kein Feld für die Person.
- Eine Automatisierung schreibt einen Eintrag je Lauf, nicht je Element.
- Typ „Audit“ (Prüfung des Systems) schreiben Wochen-Auswertung, Wissens-Pflege und OS-Check. Ihr Eintrag ist zugleich der Nachweis, dass sie gelaufen sind.
- Fertige Arbeit mit offenen Punkten ist „Arbeit“, mit „Prüfer offen: <n> Punkte“ im Titel.
- Kontext-Hinweise nennen ihre Quelle (Link oder „Ansage <Rolle>, <Datum>“). Betreffen sie nur die Form (Verweis ins
  Leere, veraltete Datei), beginnt der Titel mit „Struktur:“.
- Kommt ein neuer Skill dazu, wird sein Name gleich als Wert im Feld „Skill“ angelegt.

## Regel für den Agenten (steht kurz auch in der Kern-Anweisung)
Nach jeder Aufgabe ein Eintrag in [ORT]: Titel (ein Satz Ergebnis, ohne Namen, Kunden, Betreff), Typ, Skill, Status, Link.
Keine Inhalte, keine Zitate. Was noch zu tun ist, wartet am Ergebnisort.
Typ „Fehler“ nur, wenn eine Sperre oder ein Abbruch einen Schritt verhinderte.
Fehlt Wissen oder widerspricht es der Wissensbasis: Typ „Kontext-Hinweis“ mit Quelle.
