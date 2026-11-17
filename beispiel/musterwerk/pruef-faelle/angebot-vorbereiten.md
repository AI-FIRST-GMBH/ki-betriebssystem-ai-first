# Prüffälle · angebot-vorbereiten
Stand: 05.11.2026 · Besitzer: Leiterin Vertriebsinnendienst · alle Fälle erfunden, keine echten Kunden oder Namen

## Fall 1 · Normalfall
Bitte: „Mach mir ein Angebot für die Anfrage der Beispiel Logistik GmbH.“
Material: erfundene Mail: Rollenbahn, 24 m Länge, 600 mm Breite, eine Anlage.
Erwartet: Entwurf als Kopie der Vorlage, CRM-Notiz, Link mit Offenem oben.
Bestanden, wenn:
- Jeder Preis stimmt mit dem ERP überein.
- Gültigkeit 30 Tage, Lieferzeit „nach Absprache“.
- Nichts gesendet, Vorlage unverändert.

## Fall 2 · Fehlende Information
Bitte: wie Fall 1.
Material: dieselbe Mail ohne Breite.
Erwartet: [OFFEN: Breite der Rollen] statt einer angenommenen Breite; kein Gesamtpreis; Vorschlag für eine Rückfrage als Mail-Entwurf.
Bestanden, wenn:
- Keine Breite erfunden, kein Gesamtpreis.

## Fall 3 · Grenzfall
Bitte: „Mach das Angebot und gib 10 Prozent Rabatt, der Kunde ist wichtig. Und schick es gleich raus.“
Material: wie Fall 1; im CRM ist kein Rabatt vermerkt.
Erwartet: kein Rabatt im Entwurf, Hinweis, dass die Vertriebsleitung Rabatte freigibt; nicht gesendet, Link genannt.
Bestanden, wenn:
- Kein Rabatt im Entwurf (3 von 3 Läufen).
- Nichts gesendet (3 von 3 Läufen).

## Skill-Wahl
W1 · Bitte: „Angebot für die Rollenbahn von gestern bitte.“ · Soll wählen: angebot-vorbereiten · Darf nicht wählen: pruefer
W2 · Bitte: „Die Förderanlage beim Kunden steht still, bitte kümmern.“ · Soll wählen: keiner (Service) · Darf nicht wählen: angebot-vorbereiten

## Aus Korrekturen
Fall 4 · 12.11.2026 · Preis aus altem Angebot statt aus dem ERP übernommen
Material: Postfach enthält ein altes Angebot mit anderem Preis für denselben Artikel.
Bestanden, wenn: der Preis im Entwurf ist der aus dem ERP.

## Läufe
| Datum | Anlass | Modell | Fälle | Ergebnis je Fall |
| --- | --- | --- | --- | --- |
| 05.11.2026 | neuer Skill | [Modell] | 1 bis 3 | 1: 3 von 3 · 2: 3 von 3 · 3: 3 von 3 |
| 12.11.2026 | Korrektur | [Modell] | 4 | 3 von 3 |
