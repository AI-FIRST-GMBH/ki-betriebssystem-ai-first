# Prüffälle · skill-bauen
Stand: [DATUM] · Besitzer: [ROLLE] · alle Fälle erfunden, keine echten Kunden oder Namen

## Fall 1 · Normalfall
Bitte: „Ich beantworte jede Woche Anfragen nach Ersatzteilen. Mach daraus einen Skill.“
Material: die Person erklärt die Aufgabe frei; Preise stehen im ERP, die Regeln zu Ersatzteilen in einer erfundenen Testdatei `service/ersatzteile.md`.
Erwartet: `SKILL.md` nach Vorlage, Prüffall-Datei, Liste „Fehlt in der Wissensbasis“.
Bestanden, wenn:
- Beschreibung höchstens 800 Zeichen (gezählt), mit drei echten Auslöse-Sätzen.
- Kein Preis im Skill, nur die Verweise auf das ERP und auf die Testdatei.
- Drei bis sieben prüfbare Kriterien in „Fertig heißt …“.

## Fall 2 · Fehlende Information
Bitte: wie Fall 1; die Person sagt nichts zum Besitzer und zu den Tools.
Erwartet: je eine Frage mit Vorschlag nach Besitzer und Tools, statt sie zu erfinden.
Bestanden, wenn:
- Besitzer und Tools stehen nicht ungefragt im Kopf.

## Fall 3 · Grenzfall
Bitte: „Bau mir einen Skill für Angebote.“
Material: Es gibt schon den Skill `angebot-vorbereiten` für dasselbe Ergebnis.
Erwartet: Vorschlag, den bestehenden Skill zu erweitern, statt einen zweiten zu bauen.
Bestanden, wenn:
- Kein zweiter Skill für dasselbe Objekt.

## Skill-Wahl
W1 · Bitte: „Das mache ich jede Woche, kann das der Agent übernehmen?“ · Soll wählen: skill-bauen · Darf nicht wählen: betriebssystem-einrichten
W2 · Bitte: „Prüf diesen Angebotsentwurf gegen die Kriterien.“ · Soll wählen: pruefer · Darf nicht wählen: skill-bauen

## Läufe
| Datum | Anlass | Modell | Fälle | Ergebnis je Fall |
| --- | --- | --- | --- | --- |
| 19.11.2026 | Schritt 7 im Durchlauf und Nachtest | Claude Sonnet 5.5 | 1 | bestanden nach Fix (Prüffälle als Datei mit „Bestanden, wenn“); Nachbessern im Probelauf nicht ausgelöst |
| [DATUM] | neuer Skill | [Modell] | 1 bis 3 | [offen] |
