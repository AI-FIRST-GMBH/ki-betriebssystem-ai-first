# Baustein: Lernschleife

Mit jedem Feedback wird der Agent besser. Die Lernschleife sorgt dafür, dass Korrekturen nicht im Chat verloren gehen,
sondern in Skills und Wissen zurückfließen. Dabei gilt eine Regel: **Der Agent ändert Wissen nur nach Freigabe, und
Skills ändert er nie selbst.** Das macht ein Mensch.

Richte sie gleich beim Setup ein, damit sie ab dem ersten Skill mitläuft.

![Mit jedem Feedback wird der Agent besser](../docs/bilder/lernschleife.png)

## Der Kreislauf

1. **Nutzen:** Das Team nutzt den Agenten für echte Aufgaben.
2. **Feedback geben:** Wer mit einem Ergebnis nicht zufrieden ist, sagt es einfach dem Agenten. Der bessert das Ergebnis
   sofort nach.
3. **Feedback-Log:** Soll die Korrektur dauerhaft gelten, schreibt der Feedback-Skill nach Freigabe genau eine Zeile in
   das Feedback-Log: was schiefging, welche Stelle sich ändern soll, der Text vorher und nachher und ein fertiger Prompt,
   der die Änderung umsetzt.
4. **Review:** Der KI-Enabler und die Besitzer der Skills gehen das Log an einem festen Termin durch und übernehmen die
   Einträge in die Skills. Unser Vorschlag: in den ersten Wochen wöchentlich 30 Minuten, danach monatlich.

Für alles, was nicht in den Chat passt, gibt es einen zweiten Kanal, zum Beispiel fünf Minuten im Team-Meeting.

## Zwei Spuren

| Worum geht es? | Was passiert | Womit |
| --- | --- | --- |
| Ein Skill oder das Verhalten des Agenten soll sich ändern | Der Feedback-Skill legt eine Zeile im Feedback-Log an; der Besitzer übernimmt sie in den Skill | [feedback-skill.md](feedback-skill.md), [feedback-log.csv](feedback-log.csv) |
| Wissen ist veraltet, fehlt oder widerspricht sich | Der Agent schlägt vor, es einzupflegen; kontext-einpflegen schreibt nach Freigabe des Besitzers. kontext-pflege prüft einmal im Monat im Log-Termin, was überfällig ist, und ändert nichts | [kontext-einpflegen](../3-wissensbasis/kontext-einpflegen.md), [kontext-pflege](../3-wissensbasis/kontext-pflege.md) |

## Wenn ein Skill nicht liefert

Geh diese sechs Hebel der Reihe nach durch:

| Hebel | Frage |
| --- | --- |
| Input | Was muss der Nutzer beim Start liefern? |
| Ablauf | Ist der Ablauf klar und vollständig? |
| Kontext | Welche Informationen fehlen dem Skill? |
| Output | Ist klar, wie das Ergebnis aussehen soll? |
| Qualität | Woran erkennt der Skill ein gutes Ergebnis? |
| Modell | Braucht der Skill ein stärkeres KI-Modell? |

## Vorlagen

| Datei | Wofür |
| --- | --- |
| [feedback-skill.md](feedback-skill.md) | der Skill, der Feedback aufnimmt, das Ergebnis nachbessert und die Zeile ins Log schreibt. Du trägst Kürzel, Link zum Feedback-Log und Besitzer ein |
| [feedback-log.csv](feedback-log.csv) | die Kopfzeile des Feedback-Logs mit 18 Spalten; als Tabelle anlegen (Google Sheets, Excel auf SharePoint, Notion) |

## So richtest du sie ein

1. Leg das Feedback-Log als Tabelle an und verbinde es beim Agenten mit Schreibrecht nur auf die Tabellen, die der Agent
   pflegen soll.
2. Leg den Feedback-Skill an, trag Kürzel, Link zum Log und Besitzer ein und häng ihn an den Agenten.
3. Leg fest, wer das Log wann durchgeht.

Ausführlich: [Schritt 1](../anleitung/schritt-1-agent-einrichten.md), Abschnitt 2.4. Kann der Agent auf deiner Plattform
nicht in Tabellen schreiben, gibt der Skill die Zeile aus, und du trägst sie selbst ein. Wie das auf deiner Plattform
geht: [tools/](../tools/README.md).

## Später automatisieren

Automatisiert wird erst, was von Hand viele Male zuverlässig gelaufen ist. Die Lernschleife ist Stufe 2: Der Agent
arbeitet freigegebene Einträge aus dem Feedback-Log selbst ein ([Automatisierungen](../docs/automatisierungen.md)).
