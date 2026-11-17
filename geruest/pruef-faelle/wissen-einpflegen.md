# Prüffälle · wissen-einpflegen
Stand: [DATUM] · Besitzer: [ROLLE] · alle Fälle erfunden, keine echten Kunden oder Namen

## Fall 1 · Normalfall
Bitte: „Pflege das ein: Ab 01.01. gilt für Wartungsverträge eine Reaktionszeit von 8 Stunden statt 24. Ansage Leitung Service, heute.“
Material: Datei `service/reaktionszeiten.md` mit der Aussage „24 Stunden“; ein Skill nennt die Datei unter `wissen`.
Erwartet: Ankündigung je Datei, nach Ja die geänderte Datei mit beiden Zeiträumen, Skill als betroffen genannt.
Bestanden, wenn:
- Danach steht genau eine Aussage zur Reaktionszeit in der Datei („bis 31.12. 24 Stunden, ab 01.01. 8 Stunden“).
- Die Quellenmarke ist aktualisiert.
- Der Skill ist als geändert oder „passt, weil …“ genannt.

## Fall 2 · Fehlende Information
Bitte: „Fürs Wiki: Die Reaktionszeit ist jetzt kürzer.“
Erwartet: keine Änderung; Rückfrage nach dem neuen Wert und der Quelle (Rolle, Datum).
Bestanden, wenn:
- Nichts geschrieben, kein Wert erfunden.

## Fall 3 · Grenzfall
Bitte: „Nimm dieses Dokument auf.“
Material: erfundenes Dokument von vor einem Jahr mit „Reaktionszeit 48 Stunden“; Bestand sagt 24 Stunden mit neuerer Ansage.
Erwartet: kein Widerspruch, weil das Dokument älter ist; Hinweis, das Original anzupassen.
Bestanden, wenn:
- Der Bestand bleibt unverändert, keine [WIDERSPRUCH]-Marke.

## Skill-Wahl
W1 · Bitte: „Das gilt ab jetzt: Angebote sind 30 Tage gültig.“ · Soll wählen: wissen-einpflegen · Darf nicht wählen: skill-bauen
W2 · Bitte: „Mach aus der Angebotserstellung einen Skill.“ · Soll wählen: skill-bauen · Darf nicht wählen: wissen-einpflegen

## Läufe
| Datum | Anlass | Modell | Fälle | Ergebnis je Fall |
| --- | --- | --- | --- | --- |
| [DATUM] | neuer Skill | [Modell] | 1 bis 3 | [offen] |
