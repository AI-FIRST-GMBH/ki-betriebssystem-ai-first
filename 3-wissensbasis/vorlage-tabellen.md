# Vorlagen der Wissensbasis

## Kontext-Index

Nimm die leere Tabelle `vorlage-kontext-index.xlsx` aus diesem Ordner oder leg die fünf Tabs mit diesen Kopfzeilen selbst an. In der Vorlage ist jeder Tab als Tabelle formatiert. Die leere Zeile unter der Kopfzeile gehört zur Tabelle: Dort steht die erste Zeile.

```txt
Tab Aufgaben
Aufgabe (Trigger)	Skill	Pflichtdateien	Situativ (nur bei Bedarf)

Tab Dateien
Logischer Name	Dateiname	Ordner	Typ	beschreibung (was gilt, wann lesen)	besitzer	Datenklasse	stand	geprueft	pruefen_alle	baut_auf	Schreibweg	Link	Status

Tab Accounts
Account (vollständiger Name)	Deal-ID	Gesprächsnotizen (neueste zuerst)	Hinweis

Tab Orte
Ort	Was dort liegt	Link	Grenze

Tab Navigation
Testfrage	Erwartete Datei
```

| Tab | Zweck | Wer pflegt |
| --- | --- | --- |
| Aufgaben | Welche Aufgabe nutzt welchen Skill und welche Dateien? | KI-Enabler, bei jedem neuen Skill |
| Dateien | Alle Dateien mit Beschreibung, Besitzer, Schreibweg und Link. | Skill kontext-einpflegen, sonst KI-Enabler |
| Accounts | Notizen je Kunde oder Fall, neueste zuerst. Keine Phase und kein Owner, das steht in der führenden Tabelle. Bleibt leer, wenn ihr keine solchen Notizen führt. | Der Skill, der Notizen anlegt |
| Orte | Orte und Dateien, die nicht im Tab Dateien stehen, mit Grenze: Abteilungsprofil, Governance-Handbuch, Feedback-Log, kontext-log, Vorlage Kontextdatei, Archiv und die Zielordner für neue Dateien, je mit Link. | KI-Enabler |
| Navigation | 5 bis 10 Testfragen mit erwarteter Datei. | KI-Enabler |

**Schreibweg** hat vier Werte:

- **Agent mit Freigabe:** Der Agent schreibt nach dem Ja des Besitzers.
- **Nur Vorschlag:** Der Agent formuliert die Änderung, der Besitzer trägt sie selbst ein.
- **Nie:** Der Agent ändert hier nichts, zum Beispiel bei Rabatten und Freigabegrenzen.
- **Nur über <Skill>:** Änderungen laufen nur über diesen Fachskill.

Für Dateinamen und Orte gilt der Index, für Inhalte die Datei. Weicht der Kopf einer Datei vom Tab Dateien ab, gilt der Kopf.

## Kontext-Log

Kopfzeile in die erste Zelle einer leeren Tabelle einfügen. Art ist „einpflegen“, „neu“, „archiviert“ oder „ernte“ (die Kontext-Ernte aus der Lernschleife).

```txt
Datum	Art	Thema	Datei	Quelle	Freigabe durch
```

## Kontextdatei

So sieht jede Wissensdatei aus. Speichern als .md, Name klein mit Bindestrichen. Tabellen haben keinen Kopf, ihre Angaben stehen im Tab Dateien.

```txt
---
beschreibung: [✏️ Ein Satz: was gilt und wann man die Datei liest]
besitzer: [✏️ Rolle, die die Datei pflegt und Änderungen freigibt]
stand: [✏️ JJJJ-MM-TT, letzte inhaltliche Änderung]
geprueft: [✏️ JJJJ-MM-TT, wann der Besitzer die ganze Datei geprüft hat]
pruefen_alle: 90 Tage
baut_auf:
  - [✏️ Ordner/datei.md, nur wenn Regeln einer anderen Datei hier mitgelten, sonst Zeile löschen]
---

# [✏️ Thema]

Eine Datei, ein Thema. Die Datei sagt, was jetzt gilt, nicht wie es dazu kam.

## [✏️ Abschnitt]
- [✏️ Aussage in einem Satz]. [✏️ Quelle, z. B. Ansage Rolle, 12.10.2026]
- [OFFEN: was fehlt, Frage an Rolle]
- [WIDERSPRUCH: Datei sagt ..., Quelle X (Datum) sagt ...; Entscheidung Besitzer offen]

Siehe auch: [✏️ Dateien, die man als Nächstes braucht]

Quellen: [✏️ je Quelle einmal, mit Link oder „Ansage Rolle, Datum“]
```
