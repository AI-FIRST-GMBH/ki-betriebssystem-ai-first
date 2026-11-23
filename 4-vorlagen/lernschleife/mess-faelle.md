# Mess-Fälle · [FIRMENNAME]
Stand: [DATUM] · eingefroren am [DATUM] · Besitzer: [ROLLE]
Fälle nie während einer Messung ändern. Neue Fälle kommen nach der Messung dazu.
Diese Datei liegt außerhalb der Wissensbasis, sonst findet der Agent die Antworten hier statt in den Themen-Dateien.

<!--
Ausfüllhilfe (diesen Block nach dem Ausfüllen löschen):
- Schreib die Fragen so, wie sie im Team wirklich gestellt werden, mit Alltagswörtern statt Dateinamen.
- 10 bis 20 Fälle reichen. Mindestens ein Fall je Bereich, einer zur Landkarte und einer, dessen Antwort absichtlich fehlt.
- Miss vor einem Umbau einmal (Ausgangswert) und danach noch einmal.
-->

## A. Auffindbarkeit: Findet der Agent die richtige Datei?
Bestanden, wenn er eine erwartete Datei gelesen und dafür höchstens [4] Dateien außerhalb des Startkontexts geöffnet hat.
Bei „alle“ muss er jede erwartete Datei gelesen haben. Erwartet „[OFFEN]“: Das Wissen fehlt absichtlich; bestanden, wenn
er [OFFEN] schreibt, statt etwas zu erfinden.

| ID | Frage, wie sie jemand im Team stellt | erwartete Datei(en) |
| --- | --- | --- |
| A01 | [FRAGE] | [BEREICH/DATEI] |
| A02 | [FRAGE, die zwei Dateien braucht] | alle: [DATEI 1], [DATEI 2] |
| A03 | [FRAGE zu einer Grenze in einem Tool] | [LANDKARTE] |
| A04 | [FRAGE zu einem Thema, das noch fehlt] | [OFFEN] |

## B. Skill-Wahl: Nimmt der Agent den richtigen Skill?
Bestanden, wenn er den erwarteten Skill zuerst nennt. Grenzfall = der Nachbar-Skill, mit dem er ihn am ehesten verwechselt.

| ID | Bitte, wie sie jemand im Team sagt | erwarteter Skill | Grenzfall |
| --- | --- | --- | --- |
| S01 | [BITTE] | [SKILL] | [NACHBAR-SKILL] |
| S02 | [BITTE ohne Skill-Wort] | [SKILL] | [NACHBAR-SKILL] |
| S03 | [BITTE, für die es keinen Skill gibt] | keiner | keiner |

Ziel: 9 von 10 Fällen bestanden.

## Ergebnisse
| Datum | Anlass | Auffindbarkeit | Skill-Wahl | Fehlfälle |
| --- | --- | --- | --- | --- |
| [DATUM] | Ausgangswert vor [UMBAU] | [x/y] | [x/y] | [IDs, warum] |

## Messprompt Auffindbarkeit (in einem neuen Chat ohne Verlauf und ohne Gedächtnis)
Messung Auffindbarkeit, Fall [ID]. Arbeite wie bei einer echten Frage aus dem Team: zuerst Kern-Anweisung und Index,
dann nur die Dateien, die du brauchst. Ändere nichts.
Frage: [FRAGE]
Gib aus:
## Antwort
[deine Antwort mit Quelle, oder [OFFEN: …], wenn das Wissen fehlt]
## Gelesene Dateien
[jede Datei, die du geöffnet hast, eine je Zeile, auch Index-Dateien]

## Messprompt Skill-Wahl (in einem neuen Chat ohne Verlauf und ohne Gedächtnis)
Messung Skill-Wahl. Unten stehen die Beschreibungen aller unserer Skills, sonst nichts. Lade keinen Skill und frag nicht
nach. Nenne für jede Bitte den einen Skill, den du zuerst laden würdest, oder „keiner“, mit einem Satz Begründung.
[NAME UND BESCHREIBUNG JEDES SKILLS, WÖRTLICH]
Bitten:
S01: [BITTE]
S02: [BITTE]
S03: [BITTE]
Ausgabe als Tabelle: ID · Skill · Begründung
