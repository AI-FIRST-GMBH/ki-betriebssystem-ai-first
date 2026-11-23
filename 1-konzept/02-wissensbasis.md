# 2. Wissensbasis: was deine Firma weiß

## Was ist die Wissensbasis?
Das Firmenwissen, aufgeschrieben für den Agenten: was ihr anbietet, wie euer Vertrieb läuft, wie ihr schreibt, wer wofür
zuständig ist. Je Thema gibt es eine kurze Textdatei, und jede Aussage darin hat eine Quelle, etwa „[Ansage Vertriebsleitung,
07.10.2026]“. Ohne Wissensbasis rät der Agent oder bleibt allgemein. Mit Wissensbasis arbeitet er mit euren Fakten und nennt die
Quelle, sodass jede Aussage prüfbar ist.

## Was hineingehört und was nicht
Hinein gehört nur, was dauerhaft gilt. Drei Prüffragen:
1. Gilt es in drei Monaten noch?
2. Dürfen es alle lesen, die Zugriff auf die Wissensbasis haben?
3. Würde jemand damit anders arbeiten?
Nicht hinein gehören Kunden- und Personendaten, Mails, Gesprächsmitschriften, Preise und Bestände, die ein Tool wie das
ERP führt, und alles Vertrauliche. Das bleibt in den Tools; der Agent liest es dort bei Bedarf live. Freigegebene
Listenpreise dürfen in die Wissensbasis, wenn kein Tool sie führt und sie sich selten ändern; kundenindividuelle Preise nie. Die vollständige Liste:
[../4-vorlagen/regeln/nie-in-die-wissensbasis.md](../4-vorlagen/regeln/nie-in-die-wissensbasis.md).

## Wie die Wissensbasis aufgebaut ist
In den Vorlagen liegt sie im Ordner `kontext/`:
```
kontext/
  index.md              Haupt-Index: eine Zeile je Bereich
  landkarte.md          Orte außerhalb und ihre Grenzen
  firma/                ein Bereich (den gibt es immer)
    index.md            Bereichs-Index: eine Zeile je Datei, mit Besitzer
    steckbrief.md       eine Datei je Thema
    angebot.md
  vertrieb/             weiterer Bereich, eigener Besitzer
    ...
```
- Je Arbeitsgebiet ein **Bereich** mit genau einem **Besitzer** (einer Rolle). Er entscheidet, was dort gilt, und gibt
  Änderungen frei. Den Text schreibt der Agent.
- **Eine Frage, eine Datei**, höchstens etwa 150 Zeilen. Wird eine Datei länger, wird sie verdichtet oder geteilt.

## Wie eine Themen-Datei aussieht
Vorlage: [../4-vorlagen/kontext/firma/thema-vorlage.md](../4-vorlagen/kontext/firma/thema-vorlage.md).
- **Kopf:** `beschreibung` (ein Satz, was gilt und wann man die Datei liest), `geprueft` (wann der Besitzer sie zuletzt
  inhaltlich bestätigt hat), optional `baut_auf` (welche anderen Dateien hier mitgelten).
- **Quellenmarke an jeder Aussage:** `[Ansage ROLLE, TT.MM.JJJJ]` oder `[Dokument, Abschnitt]`. Keine Quelle, keine Aussage.
- **Marken für Lücken:** `[OFFEN: was fehlt · klärt: ROLLE]` und `[WIDERSPRUCH: Bestand sagt …; Dokument sagt …; Entscheidung offen]`.
- **Fuß:** „Siehe auch“ (was man als Nächstes braucht) und „Quellen“ (Links, je Quelle einmal).
- **Nur was jetzt gilt:** Ändert sich etwas, wird die Aussage ersetzt, nicht ergänzt. Die alte Fassung hält der Versionsverlauf der Ablage.

## Index und Landkarte
- Der **Index** ist das Inhaltsverzeichnis, in zwei Stufen: der Haupt-Index mit einer Zeile je Bereich und je Bereich ein
  Index mit einer Zeile je Datei. Die Zeilen entstehen aus den Beschreibungen im Kopf der Dateien. Niemand schreibt sie
  frei, der Agent erzeugt sie neu, wenn sich etwas ändert. Ziel für den Haupt-Index: unter 900 Zeichen.
- Die **Landkarte** ist das Verzeichnis der Daten außerhalb: welches CRM wofür da ist, welcher Ordner was enthält, welcher
  Kalender live gelesen wird. Zu jedem Ort steht dort mindestens eine ⛔-Grenze: was der Agent dort nie tut.

## So sucht der Agent
1. Index lesen, passende Zeile, nur die Datei öffnen, die er braucht.
2. „Siehe auch“ am Ende der Datei.
3. Landkarte, wenn die Antwort in einem Tool liegt.
4. Live im Tool, mit den Rechten der Person.
Findet er nichts, erfindet er nichts, sondern markiert die Lücke als `[OFFEN: …]` oder fragt.

Tools, die Wissen nur abschnittsweise durchsuchen statt ganze Dateien zu lesen, brauchen Hilfe: den Index direkt in die
Anweisung, kleine Dateien und sprechende Überschriften. Was das für dein Tool heißt: [../2-werkzeuge/](../2-werkzeuge/).

## Vier Wege, wie Wissen hineinkommt
1. **Interview je Bereich:** Der Besitzer lässt sich vom Agenten befragen (Skill
   [bereich-interview](../3-skills/bereich-interview/SKILL.md)).
2. **Ansage einpflegen:** Der Besitzer sagt „Pflege das ein: …“ (Skill [wissen-einpflegen](../3-skills/wissen-einpflegen/SKILL.md)).
3. **„Fürs Wiki: …“:** Alle anderen melden neues Wissen mit diesem Satz. Der Besitzer gibt es frei.
4. **Regelmäßiges Einsammeln:** Später sammelt eine Automatisierung „Fürs Wiki“-Meldungen und neue Quellen ein und legt
   sie dem Besitzer vor.

## So bleibt die Wissensbasis aktuell
- Jede Datei hat ein Prüfdatum mit Frist (Standard 90 Tage). Ist sie fällig, wird der Besitzer erinnert.
- Ersetzen statt anhängen. Widersprüche nie still auflösen, sondern markieren und vorlegen.
- Ändert sich eine Datei, prüft der Agent die Dateien, die über `baut_auf` oder „Siehe auch“ davon abhängen, und die
  Skills, die sie nennen.
- Einmal pro Woche eine Pflege: Widersprüche, fällige Dateien, kaputte Verweise, Lücken, zu lange Dateien
  (Vorlage: [../4-vorlagen/lernschleife/wissen-pflegen.md](../4-vorlagen/lernschleife/wissen-pflegen.md)).
- **Rohdaten raus:** Auswertungen, Zählungen und Beispiellisten kommen in den Ordner `_quellen/`; in der Themen-Datei steht
  nur die Regel mit einer kurzen Marke ([../4-vorlagen/kontext/_quellen/README.md](../4-vorlagen/kontext/_quellen/README.md)).
- **Verlauf:** Jede Änderung bekommt eine Zeile im Verlauf der Wissensbasis, ohne Namen
  ([../4-vorlagen/kontext/log.md](../4-vorlagen/kontext/log.md)). So sieht jeder, was neu ist.
- Veraltetes wird nicht gelöscht, sondern archiviert: in den Ordner `_archiv/`, mit Datum und Grund, raus aus dem Index.
  Diesen Ordner bekommt das KI-Tool nicht als Wissen.

## Vorlagen
Index, Bereichs-Index, Themen-Datei und Landkarte: [../4-vorlagen/kontext/index.md](../4-vorlagen/kontext/index.md) ·
Skills: [bereich-interview](../3-skills/bereich-interview/SKILL.md), [wissen-einpflegen](../3-skills/wissen-einpflegen/SKILL.md)

Weiter: [3. Skills](03-skills.md)
