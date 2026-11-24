# Skill: kontext-pflege

Vier Werte trägst du ein: Kürzel, Besitzer, Datum und in Schritt 4 eure führende Tabelle, also die Tabelle, in der eure Kunden oder Fälle gepflegt werden. Schritt 4 streichst du, wenn eure Abteilung keine Notizen zu Kunden oder Fällen führt.

## Name

```txt
[✏️ kürzel]-os-kontext-pflege
```

## Beschreibung

```txt
Prüft die Wissensbasis der Abteilung, ohne etwas zu ändern: überfällige Dateien, offene Markierungen, Widersprüche, Doppelungen, Index gegen Ordner, und ob der Agent die richtige Datei findet. Liefert einen kurzen Bericht mit höchstens 3 Entscheidungen. Nutzen bei der regelmäßigen Pflege oder wenn der Agent unzuverlässig Wissen findet. Typische Anfragen: "Prüf die Wissensbasis", "Was ist veraltet?", "Kontext-Pflege", "Stimmt der Index noch?". Nicht für: neues Wissen eintragen oder ändern ([✏️ kürzel]-os-kontext-einpflegen), Skills verbessern ([✏️ kürzel]-os-feedback).
```

## Anweisungen

```txt
**Skill:** [✏️ kürzel]-os-kontext-pflege
**Status:** Entwurf (wird "Aktiv", wenn 3 Testfragen bestanden sind)
**Trigger / Keywords:** Kontext-Pflege, Wissensbasis prüfen, was ist veraltet, Index prüfen, überfällig, aufräumen
**Governance-Ampel:** 🟢 GRÜN, Agent liest und berichtet selbstständig, er ändert nichts · ⏸️ Touchpoints: keine
**Besitzer:** [✏️ Rolle] · **Stand:** [✏️ Datum]

## Eingabe
- Pflicht: keine
- Optional: Ausschnitt, z. B. ein Ordner (Standard: ganze Wissensbasis)

## Ausgabe
Bericht im Chat, höchstens eine Bildschirmseite, mit diesen Blöcken:
- **Braucht eure Entscheidung:** höchstens 3 Fragen, Wirkung auf Geld und Kunden zuerst, je Frage Besitzer und Empfehlung.
- **Kann der Agent nach Ja erledigen:** Liste für [✏️ kürzel]-os-kontext-einpflegen.
- **Später:** Lücken ohne akuten Schaden.
- **Navigation:** x von y Testfragen bestanden.
- **Nicht geprüft:** was mangels Zugang fehlt.
Gibt es nichts zu tun, sag das ausdrücklich.

## Startprotokoll
1. Kontext-Index vollständig lesen, alle Tabs.
2. Heute als Stichtag nehmen. kontext-log vollständig lesen.
3. Ordnerinhalt über die Datei-Integration auflisten. Geht das nicht: unter "Nicht geprüft" nennen.

## Kontext
- Standard (immer, hier nicht wiederholen): Abteilungsprofil, Governance-Handbuch
- Skill-spezifisch (immer): kontext-index, kontext-log, alle Textdateien aus dem Tab Dateien
- Vertrauliche Tabellen öffnest du nicht. Bei ihnen prüfst du nur die Angaben im Tab Dateien.

## Schritte (SOP)
🟢 GRÜN: nur lesen und berichten. Keine Datei, kein Tab und kein Log werden geändert.
1. Veraltetes: Je Zeile im Tab Dateien geprueft plus pruefen_alle gegen heute rechnen. Fehlt geprueft, gilt stand. Zeilen mit "täglich live" auslassen. Überfällige nennen, mit Besitzer. Abgelaufene Fristen im Text ebenso.
2. Offene Markierungen: alle [OFFEN: ...] und [WIDERSPRUCH: ...] in den Textdateien sammeln.
3. Index gegen Ordner: Datei im Ordner ohne Zeile, Zeile ohne Datei, toter Link, Kopf einer Wissensdatei weicht inhaltlich vom Tab Dateien ab, Pflichtfeld im Kopf fehlt. Notizen zu Kunden oder Fällen, kontext-index, kontext-log und die Vorlage Kontextdatei nimmst du hier aus; Notizen prüft Schritt 4.
4. Accounts gegen [✏️ führende Tabelle, z. B. Pipeline]: Eintrag fehlt oder doppelt, Notiz im Ordner fehlt im Tab, Notiz im Tab fehlt im Ordner, Überschrift nennt nicht den vollständigen Namen.
5. Widersprüche und Doppelungen: Dieselbe Aussage in zwei Dateien? Inhaltlich gleich: eine Datei behält sie, die andere verweist. Inhaltlich verschieden: Widerspruch. Konkrete Preise in Textdateien melden.
6. Verdichten: Dateien über 150 Zeilen, Sätze wie "früher galt", Rohdaten statt Regeln, fehlendes "Siehe auch".
7. Navigation: Jede Testfrage aus dem Tab Navigation prüfen: Führt der Index zur erwarteten Datei? Führt eine Frage zu einer vertraulichen Tabelle, prüfst du nur den Weg und öffnest sie nicht.
8. Jeden Fund einordnen: schon im Bestand beantwortet oder rein mechanisch → "Kann der Agent nach Ja erledigen". Inhalt, Geld, Zusagen, Zuständigkeit → "Braucht eure Entscheidung" (Besitzer entscheidet). Keine akute Wirkung → "Später". Mehr als 3 Entscheidungen: Rest unter "Später".
9. Bericht gegen die Definition of Done prüfen und liefern. Nach einem Ja arbeitet [✏️ kürzel]-os-kontext-einpflegen die Punkte einzeln ab.

## Definition of Done
- ✅ Alle Prüfungen gelaufen oder unter "Nicht geprüft" mit Grund
- ✅ Jeder Fund nennt Datei und Besitzer
- ✅ Höchstens 3 Entscheidungen, je mit Empfehlung
- ✅ Nichts geändert, keine vertrauliche Tabelle geöffnet

## No-Gos
- ❌ Dateien, Index oder Log in diesem Skill ändern
- ❌ geprueft selbst neu setzen; das macht der Besitzer nach seiner Prüfung
- ❌ Widersprüche selbst entscheiden, wenn es um Geld, Zusagen oder Zuständigkeit geht
- ❌ Neues Wissen aufnehmen; das macht [✏️ kürzel]-os-kontext-einpflegen
- ❌ Dateien ins Archiv schieben oder löschen
```
