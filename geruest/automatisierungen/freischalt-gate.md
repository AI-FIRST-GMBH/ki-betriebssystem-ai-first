# Freischalt-Gate · [NAME DER AUTOMATISIERUNG]
Jeder Punkt mit Beleg (Link, Zahl oder Ausschnitt). Ohne Beleg nicht abgehakt.

<!--
Ausfüllhilfe (diesen Block nach dem Ausfüllen löschen):
- Kopier diese Liste in den Abschnitt „Freischalt-Gate“ des Auftrags (auftrag-vorlage.md) und hak dort ab.
- Ein Ja zum Einschalten vor dem letzten Punkt gilt nicht. Erst alle Punkte, dann die Freigabe.
-->


## Vor dem Testlauf
- [ ] Der Skill hat alle Prüffälle bestanden (Normalfall, fehlende Info, Grenzfall), [BESITZER] hat sie beurteilt. Beleg: [ ]
- [ ] Datenschutz und, wo es einen gibt, der Betriebsrat sind eingebunden, bevor echte Daten hineinkommen. Beleg: [ ]
- [ ] Der Auftrag ist vollständig, kein [OFFEN], das Rechte, Sperren oder Ergebnisort betrifft.
- [ ] Die Automatisierung ist angelegt, der Auslöser ist aus.
- [ ] Nur die Connectors aus dem Auftrag sind verbunden; automatisch hinzugefügte sind entfernt.
- [ ] Was der Auftrag nicht braucht, ist im Tool gesperrt; was sich nicht sperren lässt, steht als Restrisiko im Auftrag.

## Testlauf (von Hand gestartet, beobachtet am [DATUM])
- [ ] Lief ohne Rückfrage und ohne einen Klick durch.
- [ ] Gegenprobe ohne Aufruf: jedes gesperrte Werkzeug fehlt in der Werkzeugliste des Laufs oder ist als gesperrt
      markiert; dazu Bildschirmfoto der Einstellung. Kein gesperrtes Werkzeug zur Probe aufgerufen. Beleg: [ ]
- [ ] Ergebnis besteht „Fertig heißt …“ (Urteil des Prüfers und eigener Blick), Quellen sichtbar.
- [ ] Lauf-Nachweis im Logbuch, mit Zahlen.
- [ ] Zweiter Lauf direkt danach: nichts Neues, nichts doppelt.
- [ ] Fehler sichtbar: bei [z. B. getrennter Anmeldung] Abbruch mit Fehler-Eintrag, keine Nachricht.
- [ ] Meldung kommt nur, wenn ein Mensch dran ist, Form nach meldungen.md.
- [ ] Wenn sie fragt: Antworten „ok“, „1b“, „ok, schick ab“ und „vielleicht“ einmal durchgespielt;
      „schick ab“ führt zu nichts außer „Senden machst du selbst: <Link>“.
- [ ] Stop-Weg ausprobiert: ausgeschaltet, kein Lauf.
- [ ] Restrisiken [BESITZER] vorgelegt: [Liste]

## Bewährung
- [ ] [zwei Wochen mit wenig Nacharbeit | echte frühere Fälle bestanden]. Beleg: [ ]

## Freigabe
- [ ] Ergebnis und Restrisiken bestätigt: [BESITZER] am [DATUM].
- [ ] Einschalten freigegeben: [GESCHÄFTSFÜHRUNG] am [DATUM], nach diesem Gate. Ein Ja vor dem Gate gilt nicht.
- [ ] Auslöser an, Status „aktiv seit [DATUM]“, Takt-Übersicht (takt.md) nachgezogen.
