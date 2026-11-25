# 3 · Wissensbasis: Was muss er dafür wissen?

Die Wissensbasis ist ein Ordner in eurer Ablage mit dem Wissen, das die Skills brauchen. Zehn aktuelle Dokumente bringen
mehr als zweihundert alte.

## Das Prinzip

- **Nur, was die Skills wirklich brauchen.** Meist 5 bis 12 Dateien, eine je Thema. Was im Profil steht, schreibst du
  nicht noch einmal auf.
- **Jede Datei hat einen Besitzer und ein Datum.** Oben steht ein kurzer Kopf: was gilt, wer pflegt, Stand, wann zuletzt
  geprüft.
- **Jede Aussage hat ihre Quelle.** Lücken und Widersprüche stehen sichtbar im Text, als [OFFEN: …] und
  [WIDERSPRUCH: …]. Die KI überspielt sie nicht.
- **Der Agent sucht nicht auf gut Glück.** Ein Wegweiser und der Skill sagen ihm, welche Datei zu welcher Aufgabe gehört.
- **Der Agent ändert Wissen nur nach Freigabe des Besitzers.**

```mermaid
flowchart LR
    A["Agent<br/>liest zuerst den Index"] --> I["kontext-index<br/>welcher Skill, welche Datei"] --> S["Skill<br/>nennt seine Dateien"] --> D["Datei<br/>mit Besitzer und Quelle"]
```

## Die Vorlage

Unser Vorschlag heißt Kontext-Layer. Er hat drei Teile:

| Teil | Dateien | Wofür |
| --- | --- | --- |
| Wissen aufschreiben | [prompt-w1-themen-festlegen.md](prompt-w1-themen-festlegen.md), [prompt-w2-bestand-pruefen.md](prompt-w2-bestand-pruefen.md), [prompt-w3-dokument-aufbereiten.md](prompt-w3-dokument-aufbereiten.md), [prompt-w4-zusammenziehen.md](prompt-w4-zusammenziehen.md), [prompt-w5-interview.md](prompt-w5-interview.md), [vorlage-kontextdatei.md](vorlage-kontextdatei.md) | Themen festlegen, Bestand prüfen, dann je nach Quelle: ein altes Dokument kürzen (W3), Verstreutes zusammenziehen (W4) oder Wissen aus einem Kopf im Interview aufschreiben (W5). Heraus kommt je Thema eine Datei mit Kopf |
| Wegweiser | [vorlage-kontext-index.xlsx](vorlage-kontext-index.xlsx), [vorlage-kontext-log.xlsx](vorlage-kontext-log.xlsx), [vorlage-tabellen.md](vorlage-tabellen.md), [prompt-index-einrichten.md](prompt-index-einrichten.md) | der Index sagt, welcher Skill und welche Datei zu einer Aufgabe gehören. Das Log hält jede Änderung in einer Zeile fest. Der Prompt füllt den Index mit dir |
| Aktuell halten | [skill-kontext-einpflegen.md](skill-kontext-einpflegen.md), [skill-kontext-pflege.md](skill-kontext-pflege.md), [vorlage-ergaenzung-notizen.md](vorlage-ergaenzung-notizen.md) | einpflegen trägt neues Wissen nach Freigabe ein. Pflege prüft, was überfällig ist oder sich widerspricht, und ändert nichts |

Der Index ist bewusst eine Tabelle: Verbundene Textdateien liest ein Agent meist nur abschnittsweise, Tabellen liest er
ganz.

Einrichten: [Ablauf](../ablauf-fuer-die-ki.md), Abschnitt 1.6, Schritt 3 und Schritt 4.

## Auf deiner Plattform

| | Langdock |
| --- | --- |
| Ordner verbinden | am Agenten „Folders“ › „Add folders“: SharePoint, OneDrive, Google Drive oder Confluence. Abgleich einmal täglich, sofort über „Refresh“ |
| Rechte | Langdock prüft je Person mit ihrer eigenen Verbindung. Was sie in der Ablage nicht lesen darf, findet der Agent für sie nicht |
| Tabellen lesen | Tabellen im verbundenen Ordner liest der Agent ganz |
| Schreiben | über SharePoint und Excel oder Google Drive und Google Sheets, mit Bestätigung je Aktion |

Klickwege und Belege: [Langdock](../plattformen/langdock.md).

## Was du anders machen kannst

- **Klein anfangen:** ein Ordner mit fünf Dateien, und jeder Skill nennt seine Dateien beim Namen. Index und Log
  brauchst du, sobald es mehr Dateien werden oder der Agent selbst einpflegen soll.
- **Ablageort:** SharePoint, OneDrive oder Google Drive. Entscheidend ist, dass der Agent dort lesen kann.
- **Kann der Agent nicht schreiben:** Die Skills geben die neue Fassung oder Zeile aus, und der Besitzer trägt sie ein.
- **Bleiben muss:** der Kopf mit Besitzer und Stand, die Quelle an jeder Aussage und die Freigabe vor jeder Änderung.
