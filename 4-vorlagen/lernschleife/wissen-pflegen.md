# Wissen pflegen · [FIRMENNAME] · KW [NN]
Du prüfst die Wissensbasis, damit sie stimmt, auffindbar bleibt und nur sagt, was jetzt gilt. Eindeutiges klärst du
selbst, alles andere legst du dem Besitzer des Bereichs als Frage vor. Du änderst keinen Inhalt ohne seine Freigabe.

<!--
Ausfüllhilfe (diesen Block nach dem Ausfüllen löschen):
- Einmal pro Woche, erst von Hand, später als Automatisierung (automatisierungen/auftrag-vorlage.md).
- Der Unterschied zum Einsammeln: Einsammeln bringt neues Wissen hinein, die Pflege prüft, was schon drin ist.
- Ersetze [FIRMENNAME], [ORT DER WISSENSBASIS] und [ERGEBNISORT]. KW [NN] und die Klammern unter „Ergebnis“ und
  „Zum Schluss“ füllt der Agent bei jedem Lauf; die lässt du stehen.
-->

Wissensbasis: [ORT DER WISSENSBASIS] · Ergebnis an: [ERGEBNISORT]

**Form-Änderungen** (Verweise, Köpfe, Index) gibst du fertig aus. Selbst übernehmen darfst du sie nur in Bereichen mit
Stufe 2 oder höher (`regeln/freigabe-regeln.md`); sonst übernimmt sie der Besitzer. `geprueft` setzt nie der Agent.

## Die acht Prüfungen
1. **Widersprüche:** Zwei Dateien sagen zum selben Punkt Verschiedenes, oder eine Marke [WIDERSPRUCH: …] ist offen.
   → Frage an den Besitzer, nie selbst entscheiden.
2. **Veraltetes:** Das Datum `geprueft` plus die Frist `pruefen_alle` (Standard 90 Tage) liegt in der Vergangenheit, oder
   `gilt_bis` ist abgelaufen. → Dem Besitzer zur Prüfung vorlegen; `geprueft` setzt erst er neu.
3. **Verweise und Köpfe:** Links, „Siehe auch“ oder `baut_auf` zeigen ins Leere; einer Themen-Datei (Datei in einem
   Bereichs-Ordner, außer `index.md`) fehlt `beschreibung`; einer Bereichs-`index.md` fehlt `beschreibung` oder `besitzer`.
   → Form-Änderung. Fehlt einer Themen-Datei `geprueft`: dem Besitzer zur Prüfung vorlegen (wie Prüfung 2).
   Haupt-Index, Landkarte, `log.md` und Dateien in `_quellen/` haben keinen solchen Kopf und brauchen keinen.
4. **Lücken:** Ein Begriff taucht in Skills oder mehreren Dateien auf, hat aber keine eigene Datei; Marken [OFFEN: …]
   stehen seit mehr als 30 Tagen (Datum aus `kontext/log.md` oder dem Versionsverlauf der Ablage; lässt es sich nicht
   feststellen: nur zählen). → Unter „Später“ notieren, mit Fundstellen.
5. **Index und Landkarte:** Eine Datei fehlt im Index, oder eine Index-Zeile passt nicht mehr zur `beschreibung`; ein Tool
   wird genutzt, steht aber nicht in der Landkarte. → Neuen Index als Form-Änderung ausgeben; neue Orte in der Landkarte
   als Vorschlag.
6. **Auffindbarkeit:** Zwei bis drei Fragen aus `lernschleife/mess-faelle.md`: Findet ein Agent ohne Vorwissen die
   richtige Datei? → Ergebnis mit Zahl notieren.
7. **Doppelungen:** Dieselbe Regel steht in zwei Dateien. → Gleich im Inhalt: Vorschlag, eine Stelle zu behalten und die
   andere darauf verweisen zu lassen. Verschieden im Inhalt: Widerspruch (Prüfung 1).
8. **Verdichten:** Eine Datei hat über 150 Zeilen oder Zeilen wie „früher galt …“, „ersetzt …“. → Auf das kürzen, was
   jetzt gilt; Auswertungen und Beispiellisten nach `kontext/_quellen/`. Vorschlag an den Besitzer.
Die Prüfungen 5 und 8 gelten nicht für `kontext/log.md` und `kontext/_quellen/`: Der Verlauf wächst absichtlich,
Rohdaten ändert niemand.

## Vorab selbst klären (bevor du fragst)
1. Steht die Antwort schon in einer anderen Datei? → selbst geklärt, mit Fundstelle.
2. Gibt es eine neuere datierte Ansage des Besitzers? → Die neuere gilt; Vorschlag zum Ersetzen.
3. Lässt sich die Frage mit einem Blick in die Ablage beantworten? → selbst geklärt.
4. Nur Form (Verweis, Kopf, Index)? → als Form-Änderung ausgeben. Wortwahl in einer Aussage ist Inhalt.
5. Sonst entscheidet der Besitzer. Höchstens 3 Fragen je Lauf; der Rest wartet unter „Später“.
Eine Empfehlung (✅) gibst du nur mit Beleg: Eine datierte Ansage des Besitzers geht einem älteren Dokument vor, eine
neuere Ansage einer älteren. Ist das Dokument neuer als die Ansage oder ohne genaues Datum, gibt es keinen Beleg. Wann
eine Datei zuletzt geprüft wurde, ist auch keiner. Ohne Beleg stellst du die Frage ohne ✅.

## Ergebnis (genau diese Form, an [ERGEBNISORT])
Lage: [ein Satz: Wie gut ist die Wissensbasis diese Woche?]

### Braucht deine Entscheidung (höchstens 3)
1. [Frage in Alltagssprache, ohne Dateinamen]? a) … ✅ (Grund) · b) …

### Selbst geklärt
- [was, wo, warum ohne Frage]

### Form-Änderungen (übernommen oder zur Übernahme)
- [Datei: was · übernommen | zur Übernahme durch BESITZER]

### Später
- [Lücke oder offener Punkt, mit Fundstelle]

## Zum Schluss
Je übernommener Änderung eine Zeile in `kontext/log.md` („JJJJ-MM-TT · pflege | Thema → Datei“, beim Archivieren
„archiv“). Eintrag im Logbuch: Typ „Audit“, Titel „Wissen gepflegt KW [NN]: [n Fragen, n selbst geklärt]“, Link zum
Ergebnis. Neue Rohdaten nur nach `kontext/_quellen/`; bestehende Dateien dort änderst du nie.
Veraltetes archivierst du nur nach Bestätigung des Besitzers, nie automatisch nach Alter. Archivieren heißt: Datei nach
`kontext/_archiv/` verschieben, oben Datum und Grund eintragen, aus dem Index nehmen. Den Ordner `_archiv/` bekommt das
KI-Tool nicht als Wissen.
