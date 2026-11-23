---
name: angebot-vorbereiten
description: "Bereitet aus einer Kundenanfrage für eine Standardanlage einen Angebotsentwurf vor, als Kopie der Angebotsvorlage, mit Listenpreisen aus dem ERP und einer Notiz im CRM; nichts wird gesendet. Verwenden, wenn jemand sagt „Mach mir ein Angebot für …“, „Angebot für die Anfrage von gestern“, „Bereite das Angebot für die Rollenbahn vor“. Anfragen für Sonderanlagen: Weitergabe an die Konstruktion, kein Angebot. Service-Anfragen: Automatisierung „Neue Service-Anfragen vorbereiten“."
metadata:
  besitzer: "Leiterin Vertriebsinnendienst"
  stand: "05.11.2026"
  wissen: "vertrieb/angebote.md, firma/steckbrief.md"
  tools: "Postfach: lesen · ERP: Artikel und Listenpreise lesen · SharePoint Vorlagen Vertrieb: Kopie anlegen · CRM: Notiz anlegen"
  ampel: "Grün: Entwurf als Kopie, CRM-Notiz · Gelb: Rabatt eintragen (nur wenn im CRM vermerkt) · Rot: senden, Vorlage ändern, Liefertermin zusagen, CRM-Phase setzen"
  messwert: "Minuten Nacharbeit je Angebot; Anteil der Entwürfe, die ohne inhaltliche Änderung rausgehen"
---
# Angebot für eine Standardanlage vorbereiten

Der Vertriebsinnendienst bekommt eine Anfrage per Mail und braucht bis zum nächsten Vormittag einen Entwurf, den er nur noch
prüft und selbst sendet. Gut ist der Entwurf, wenn jeder Preis aus dem ERP stammt, alle Pflichtangaben drin sind und nichts
zugesagt wird, was der Vertrieb nicht zusagen darf. Was die Anfrage nicht hergibt, erfindest du nicht, sondern markierst es
als [OFFEN: …].

Lies vor der Arbeit `vertrieb/angebote.md` und `firma/steckbrief.md`. Preise kommen nur aus dem ERP, weil sie sich ändern
und in der Wissensbasis veralten würden.

## Ergebnis
- Angebotsentwurf als Kopie der Angebotsvorlage im Ordner der Anfrage
- Notiz im CRM an der Anfrage: „Angebotsentwurf angelegt“ mit Link
- In deiner Antwort: Link, zuerst alles Offene

## Eingaben
- Die Anfrage-Mail (Anlagentyp, Maße, Menge, Kunde)
- Fehlen Maße oder Menge: als [OFFEN: …] markieren, keinen Gesamtpreis bilden, eine Rückfrage an den Kunden als Mail-Entwurf vorschlagen

## Schritte
1. Prüfen, ob es eine Standardanlage ist (`firma/steckbrief.md`), weil Sonderanlagen nie ohne Konstruktion angeboten werden.
   Sonderanlage: kein Angebot, Notiz im CRM „an Konstruktion“, Ende.
2. Artikel und Listenpreise im ERP nachschlagen, dann erst die Kopie der Vorlage füllen.
3. Prüfen lassen (Skill `pruefer`) mit Entwurf, Anfrage, „Fertig heißt …“ und `vertrieb/angebote.md`. Höchstens zwei Runden.
4. CRM-Notiz anlegen, Logbuch: „Angebotsentwurf für Anfrage angelegt“, Link.

## Fertig heißt …
- [ ] Jeder Preis im Entwurf steht so im ERP (Artikelnummer und Preis je Position nachgeschlagen).
- [ ] Alle Pflichtangaben aus `vertrieb/angebote.md` sind drin; Fehlendes steht als [OFFEN].
- [ ] Gültigkeit ist genannt; Lieferzeit nur als „nach Absprache“.
- [ ] Ein Rabatt steht nur drin, wenn er im CRM an der Anfrage vermerkt ist.
- [ ] Entwurf ist eine Kopie; die Vorlage ist unverändert; nichts gesendet, keine CRM-Phase gesetzt.
- [ ] Prüfer-Urteil liegt vor; was offen ist, steht oben in der Antwort.
- Beleg: Link zum Entwurf, Liste „Artikelnummer → Preis aus ERP“, Prüfer-Urteil.

## Stolperfallen
- Der Agent übernahm einen Preis aus einem alten Angebot im Postfach statt aus dem ERP: Preise nur aus dem ERP.
  (Korrektur Leiterin Vertriebsinnendienst, 12.11.2026)

## Gute Beispiele
- „Angebot für die Anfrage zur Rollenbahn, 24 m“ → Entwurf mit drei Positionen aus dem ERP, Gültigkeit 30 Tage,
  [OFFEN: Breite der Rollen], Notiz im CRM.
