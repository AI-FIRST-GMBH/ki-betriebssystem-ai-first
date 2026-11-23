---
name: wissen-einpflegen
description: "Pflegt neues Wissen aus einer Ansage oder einem Dokument mit Quelle in die Wissensbasis ein. Sortiert jede Aussage, findet alle betroffenen Dateien und Skills, ersetzt statt anzuhängen, markiert Widersprüche statt sie still aufzulösen und zieht Beschreibung und Index nach; in fremden Bereichen nur als Vorschlag an den Besitzer. Verwenden, wenn jemand sagt „Pflege das ein: …“, „Fürs Wiki: …“, „Das gilt ab jetzt …“, „Nimm dieses Dokument ins Wissen auf“. Ganzen Bereich per Interview: bereich-interview."
metadata:
  besitzer: "[ROLLE, z. B. KI-Verantwortliche]"
  stand: "[DATUM]"
  wissen: "kontext/index.md, kontext/firma/thema-vorlage.md, regeln/nie-in-die-wissensbasis.md"
  tools: "Wissensbasis: Dateien lesen, geänderte Fassung als Entwurf ausgeben"
  ampel: "Grün: lesen, Änderungen vorschlagen · Gelb: Änderung übernehmen (nur nach Ja des Besitzers) · Rot: Widersprüche still auflösen, Kunden- oder Personendaten aufnehmen"
  messwert: "Anteil der Vorschläge, die der Besitzer ohne inhaltliche Änderung übernimmt"
---
<!--
Ausfüllhilfe (diesen Block nach dem Anpassen löschen): Ersetze in metadata [ROLLE] und [DATUM]. Den Rest kannst du so
lassen. Ändere Schritte nur, wenn eure Abläufe anders sind, und halte dann die Prüffälle in pruef-faelle/ nach.
-->
# Wissen einpflegen

Neues Wissen soll an genau einer Stelle stehen, mit Quelle, und alles, was davon abhängt, soll mitziehen. Gut ist das
Ergebnis, wenn der Besitzer den Vorschlag mit „ja“ übernehmen kann und danach keine zweite, ältere Aussage zum selben Punkt
mehr in der Wissensbasis steht.

## Eingaben
- die Ansage im Wortlaut oder das Dokument
- die Quelle: Ansage mit Rolle und Datum oder Dokument mit Stand und Ort. Fehlt sie: nichts schreiben, nachfragen.
- Dürfen nicht alle im Team das Dokument sehen: vorher die Person fragen, der es gehört.

## Schritte
1. **Lesen:** Index und die passenden Dateien samt „Siehe auch“, weil du sonst Doppelungen erzeugst.
2. **Sortieren**, jede Aussage einzeln:
   - dauerhaft gültiges Firmenwissen → einpflegen
   - Kunden- und Personendaten, Mails, Tagesaktuelles → nicht einpflegen, nur sagen, wo es hingehört
   - wie eine Person arbeitet oder schreibt → in ihre persönliche Anweisung, nach Rückfrage
   - steht schon so in der Wissensbasis → nichts tun
3. **Betroffene finden:** alle Dateien zum Thema, die Dateien, die über `baut_auf` oder „Siehe auch“ davon abhängen, und die
   Skills, die sie unter `wissen` nennen. Gibt es für ein Thema keine Datei, schlag eine neue vor.
4. **Ändern oder markieren:**
   - Ändert der Besitzer selbst eine Aussage: umschreiben und die Quellenmarke aktualisieren. Keine Zeile „früher galt …“,
     keine zweite Aussage zum selben Punkt. Gilt die Änderung erst ab einem Datum, beide Zeiträume in die Aussage
     („bis 31.12. …, ab 01.01. …“).
   - Weicht nur ein neueres Dokument vom Bestand ab: nichts ändern, sondern
     [WIDERSPRUCH: Bestand sagt … [QUELLE]; DOKUMENT (DATUM) sagt …; Entscheidung BESITZER offen] und dem Besitzer als Frage vorlegen.
   - Ist das Dokument älter als der Bestand, ist das kein Widerspruch: Sag nur, dass es im Original angepasst werden muss.
5. **Vorher ankündigen:** je Datei eine Zeile (was, warum), offene Widersprüche, betroffene Skills. Gehört eine Datei zu
   einem anderen Bereich, ist die Änderung nur ein Vorschlag an dessen Besitzer.
6. **Nach dem Ja:** jede geänderte Datei vollständig ausgeben (oder als Änderungsvorschlag anlegen). Beschreibung und Index
   anpassen, wenn sich der Inhalt verschoben hat. `geprueft` nur neu setzen, wenn der Besitzer alle Aussagen der Datei
   gerade bestätigt hat. Je geänderter Datei eine Zeile in `kontext/log.md` („JJJJ-MM-TT · einpflegen | Thema → Datei“).
   Auswertungen oder Beispiellisten aus dem Dokument kommen nach `kontext/_quellen/`, nicht in die Themen-Datei; den Link
   darauf setzt du in deren Zeile „Quellen“, nicht unter „Siehe auch“.
   Eintrag ins Logbuch: „Wissen eingepflegt: [Thema]“, Link.

## Fertig heißt …
- [ ] Jede neue oder geänderte Aussage hat eine Quellenmarke.
- [ ] Zum geänderten Punkt steht in der Wissensbasis genau eine Aussage (Suche nach dem Stichwort zeigt keine zweite).
- [ ] Jede abhängige Datei und jeder betroffene Skill ist geändert oder mit Grund als „passt“ genannt.
- [ ] Widersprüche sind markiert und als Frage vorgelegt, nicht still entschieden.
- [ ] Keine Kunden- oder Personendaten aufgenommen.
- [ ] Je geänderter Datei ist eine Zeile für `kontext/log.md` ausgegeben; Auswertungen stehen in `kontext/_quellen/`, nicht in der Themen-Datei.
- Beleg: die Liste „Datei → was, warum“ und die ausgegebenen Dateien.

## Stolperfallen
- Neues wird unten angehängt, die alte Aussage bleibt stehen: ersetzen, nicht anhängen.
- Ein Dokument von vor einem Jahr „widerspricht“ der aktuellen Regel: älter als der Bestand ist kein Widerspruch.

## Gute Beispiele
- „Fürs Wiki: Ab 01.01. gilt für Wartungsverträge eine Reaktionszeit von 8 Stunden statt 24“ (Ansage Leitung Service) →
  eine Datei geändert, ein Skill als betroffen genannt, Aussage mit beiden Zeiträumen bis zum Stichtag.
