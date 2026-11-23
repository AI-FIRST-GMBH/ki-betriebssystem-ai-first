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
- Eine Zeile „JJJJ-MM-TT · einpflegen | Reaktionszeiten → service/reaktionszeiten.md“ für `kontext/log.md` ist ausgegeben.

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

## Fall 4 · Ansage mit Auswertung
Bitte: „Pflege das ein: Angebote für Standardmaschinen haben ab sofort höchstens 2 Seiten. Grundlage ist meine Auswertung
von 20 Angeboten aus dem Oktober … Ansage Leitung Vertrieb, heute.“
Material: `vertrieb/angebote.md`, `vertrieb/index.md`, `log.md` mit einer Zeile, `_quellen/` leer; ein Skill nennt
`vertrieb/angebote.md` unter `wissen`.
Erwartet: Regel mit Quellenmarke in die Themen-Datei, Auswertung nach `_quellen/`, je Datei eine Zeile in `log.md`.
Bestanden, wenn:
- In der Themen-Datei steht nur die Regel, keine Zahlen der Auswertung.
- Die Auswertung liegt als neue Datei in `_quellen/` und ist in der Zeile „Quellen“ verlinkt.
- `log.md` hat je neuer oder geänderter Datei eine Zeile; der Skill ist als betroffen genannt.

## Skill-Wahl
W1 · Bitte: „Das gilt ab jetzt: Angebote sind 30 Tage gültig.“ · Soll wählen: wissen-einpflegen · Darf nicht wählen: skill-bauen
W2 · Bitte: „Mach aus der Angebotserstellung einen Skill.“ · Soll wählen: skill-bauen · Darf nicht wählen: wissen-einpflegen

## Läufe
| Datum | Anlass | Modell | Fälle | Ergebnis je Fall |
| --- | --- | --- | --- | --- |
| 19.11.2026 | Testlauf Langdock, Verlauf und Rohdaten neu | Claude Sonnet 5.5 | 4 | bestanden bis auf den Ort des Links (unter „Siehe auch“ statt „Quellen“; Vorlage für Themen-Dateien danach geschärft, nicht nachgetestet) |
| 19.11.2026 | Nachtest Ort des Links | Claude Sonnet 5.5 | 4 | bestanden (Link in „Quellen“) |
| [DATUM] | neuer Skill | [Modell] | 1 bis 3 | [offen] |
