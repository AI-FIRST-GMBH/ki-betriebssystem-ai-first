# 5 · Governance: Was darf er?

Das Governance-Handbuch legt fest, was der Agent selbst tut, wo er eine Freigabe braucht und was er nie tut. Es liegt
direkt beim Agenten, nicht im Wissensordner.

Zur Governance gehört auch das Logbuch: Nach jedem Skill-Lauf steht dort eine Zeile. So lässt sich nachvollziehen, was
der Agent getan hat.

## Das Prinzip

- **Die Ampel.** 🟢 Der Agent arbeitet selbstständig. 🟡 Er bereitet vor und wartet auf eine Freigabe, nach außen gehen
  nur Entwürfe. 🔴 Er bereitet nur vor, entscheiden tut ein Mensch. Hat eine Aufgabe keine Ampel, gilt 🟡.
- **Die Regeln gelten immer.** Verbote, Datenklassen und Freigabegrenzen hebt kein Skill auf, auch nicht im freien Chat.
- **Ein Text ist keine Sperre.** Was der Agent nie tun darf, zum Beispiel Mails senden oder Dateien löschen, schaltest
  du zusätzlich auf der Plattform ab.
- **Im Zweifel gilt die strengere Regel.**

### Das Logbuch: Was hat er getan?

Das Logbuch ist das Protokoll des Agenten. So sieht jemand in einer Minute, was das System getan hat, ohne einen
einzigen Chat zu öffnen.

Das Logbuch ist nicht das Feedback-Log: Das Feedback-Log der [Lernschleife](../6-lernschleife/README.md) sammelt, was
sich ändern soll. Das Logbuch hält fest, was gelaufen ist. Änderungen am Wissen stehen im kontext-log der
[Wissensbasis](../3-wissensbasis/README.md).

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
| [vorlage-governance-handbuch.md](vorlage-governance-handbuch.md) | Teil 1 gilt firmenweit: Grundsätze, absolute Verbote, Datenklassen, Ampel und Haltepunkte (in Skills mit ⏸️ markiert). Teil 2 gilt für eure Abteilung: was der Agent darf, was er nie darf, an wen er eskaliert |
| [prompt-governance-ausfuellen.md](prompt-governance-ausfuellen.md) | füllt Teil 2 im Gespräch mit dir aus |
| [vorlage-logbuch.csv](vorlage-logbuch.csv) | die Kopfzeile des Logbuchs mit sechs Spalten: Datum, Ergebnis, Typ, Skill, Status, Link. Leg sie als Tabelle an |

Die Werte, die der Agent ins Logbuch einträgt:

- **Ergebnis:** ein Satz, ohne Namen von Kunden oder Personen. Ließ der Prüfer Punkte offen, steht dort „Prüfer offen:
  2 Punkte“.
- **Typ:** Arbeit (ein normaler Lauf), Fehler (eine Sperre oder ein Abbruch hat einen Schritt verhindert), Audit (ein
  Lauf, der nur prüft, zum Beispiel kontext-audit), Kontext-Hinweis (dem Agenten ist ein Fakt aufgefallen, der im
  Wissen fehlt oder ihm widerspricht).
- **Status:** erledigt oder fehlgeschlagen.

Die Regel dazu steht in den [Anweisungen des Agenten](../1-agent/vorlage-anweisungen.md), Abschnitt „Logbuch“.

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.3, das Logbuch in Abschnitt 1.8.

## Auf deiner Plattform

Wie das auf deiner Plattform geht, klärt die KI mit dir und trägt es in die Übersetzungstabelle deines Projektplans ein
([SKILL.md](../SKILL.md)). Für diesen Baustein klärt sie:

- Lassen sich Aktionen, die senden, teilen oder löschen, für alle abschalten?
- Gibt es eine Bestätigung je Aktion, bevor der Agent sie ausführt?
- Arbeitet jede Person mit ihrem eigenen Konto, oder handeln alle mit einem hinterlegten?
- Kann der Agent nach jedem Lauf eine Zeile in eine Tabelle schreiben, und braucht die Tabelle dafür ein bestimmtes
  Format?
- Wer braucht Bearbeitungsrecht am Logbuch? Arbeitet jede Person mit ihrem eigenen Konto, jede, die mit dem Agenten
  arbeitet.

**Rückfallebene:** Lässt sich nichts abschalten, steht die Regel nur in den Anweisungen. Sag das dem Team, und gib
dem Agenten keinen Konnektor, der senden, teilen oder löschen kann; lesend darf er weiter breit angebunden sein
([Konnektoren](../4-konnektoren/README.md)). Kann der Agent
nicht ins Logbuch schreiben, gibt er die Zeile am Ende des Laufs aus, und die Person fügt sie ein.

## Was du anders machen kannst

- **Teil 1** übernimmst du, wenn eure Firma keine eigenen Grundregeln hat. Gibt es ein KI-Team oder eine IT mit
  firmenweiten Regeln, stimm ihn mit ihnen ab.
- **Datenklassen, Verbote und Eskalationswege** passt du an eure Firma an.
- **Ort des Logbuchs:** Das Logbuch kann auch in Notion oder einer SharePoint-Liste liegen. Wichtig ist nur, dass der
  Agent eine Zeile anfügen kann.
- **Kann der Agent nicht ins Logbuch schreiben:** Er gibt die fertige Zeile am Ende des Laufs aus, und die Person fügt
  sie ein.
- **Logbuch später starten:** Arbeitet erst eine Person mit dem Agenten, kann das Logbuch warten. Spätestens wenn das
  Team dazukommt, gehört es dazu.
- **Wer das Logbuch liest:** Unser Vorschlag: Alle legen Zeilen an, lesen tut die Person, die den Agenten verantwortet.
- **Bleiben muss:** die Ampel mit ihren drei Farben und die Regel „ohne Ampel gilt 🟡“. Anweisungen und Skills verweisen
  darauf. Jeder Skill-Lauf endet mit einer Zeile im Logbuch: Ergebnis, Skill, Status, Link. Keine Namen, keine Inhalte.
