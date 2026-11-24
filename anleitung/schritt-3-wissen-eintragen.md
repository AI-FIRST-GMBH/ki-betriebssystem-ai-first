# Schritt 3: Wissen eintragen

Zehn aktuelle Dokumente bringen mehr als zweihundert alte. In die Wissensbasis kommt nur, was eure Skills wirklich brauchen, meist 5 bis 12 Dateien, eine je Thema. Was im Abteilungsprofil steht, schreibst du nicht noch einmal auf.

Du gehst in vier Schritten vor, für die ersten drei gibt es Prompts:

1. **Themen festlegen:** Aus dem Abteilungsprofil ableiten, welche Dateien ihr braucht, mit Priorität (Prompt W1).
2. **Bestand prüfen:** Was ist da, was ist veraltet, was widerspricht sich, was fehlt (Prompt W2)?
3. **Aufbereiten:** Je nachdem, wo das Wissen heute steckt, nimmst du einen von drei Wegen. Gibt es ein langes oder altes Dokument, kürzt und aktualisierst du es (W3). Steckt es verstreut in Mails, Tickets und Tabellen, ziehst du es zusammen (W4). Die KI erkennt dabei den Normalfall meist gut, Sonderfälle klärst du danach mit der zuständigen Person. Steckt es nur im Kopf einer Person, schreibst du es im Interview auf (W5).
4. **Besitzer festlegen:** Für jede Datei klärst du, wer sie bis wann aufbaut und wer sie danach aktuell hält. Im Kopf jeder Datei stehen Beschreibung, Besitzer, Stand, geprüft am und „prüfen alle 90 Tage“.

Damit der Agent das Wissen auch findet, braucht er zwei Dinge: den Kontext-Index als Wegweiser (schritt-1-agent-einrichten, Abschnitt 2.6) und Skills, die ihre Dateien beim Namen nennen.

Die Prompts W3 bis W5 geben die fertige Datei als Codeblock aus. Kopier sie, speichere sie als Markdown-Datei (.md) mit einem sprechenden Namen wie leistungen.md und leg sie in den Wissensordner des Agenten. So geht's: Text in einen einfachen Editor kopieren (Windows: Editor, Mac: TextEdit mit „In reinen Text umwandeln“), als name.md speichern und in den Ordner hochladen. Bei einer bestehenden Datei ersetzt du sie durch die neue Version, damit der Link gleich bleibt. Word- oder PDF-Dateien wandelst du vorher mit Prompt W3 um. Dann trägst du die Datei im kontext-index ein (Tab Dateien, bei Bedarf Tab Aufgaben). Beim ersten Mal füllt das der Start-Prompt für alle Dateien auf einmal. Den Dateinamen trägst du im Abschnitt „Kontext“ jedes Skills ein, der sie braucht. Läuft der Skill kontext-einpflegen schon, kann er neue Dateien nach deiner Freigabe selbst anlegen und eintragen.

