# Update: Wissensbasis nachrüsten

Dein Agent bekommt einen Wegweiser für sein Wissen und zwei Helfer, die es aktuell halten. Du baust nichts neu, du ergänzt drei Dinge. Danach findet der Agent Wissen zuverlässiger und pflegt es nach deiner Freigabe selbst ein.

Kurz erklärt: **Index** ist die Tabelle kontext-index, das Inhaltsverzeichnis deines Wissens. **Kopf** ist der kurze Steckbrief ganz oben in einer Textdatei. **Datenklasse** sagt, wie vertraulich etwas ist (siehe Governance-Handbuch). **Schreibweg** sagt, ob und wie der Agent eine Datei ändern darf. **Refresh** gleicht den Ordner sofort ab.

**Vorher:** Mach dir eine Kopie deiner aktuellen Anweisungen.

### Schritt 1 · Anweisungen aktualisieren (10 Minuten)

Führ den Update-Prompt in einem normalen Chat aus, nicht im Agenten. Trag oben Kürzel und Wissensordner ein und füg ganz unten deine kompletten aktuellen Anweisungen ein. Kopier das Ergebnis zurück in die Anweisungen deines Agenten.

> Prompt: [Update-Prompt](update-prompt.md)

### Schritt 2 · Skills und Tabellen anlegen (10 Minuten)

1. Kopiere aus [3-wissensbasis/vorlagen/](../../3-wissensbasis/vorlagen/) „kontext-index“, „kontext-log“ und „vorlage-kontextdatei.md“ in deinen Wissensordner und lösche in beiden Tabellen die Beispielzeilen. Nutzt ihr Google Drive, kannst du sie auch aus dem [Muster-Ordner in Google Drive](https://drive.google.com/drive/folders/1f30kvVALCgdoMthwvVHAHBUzWxogTQ_f) kopieren.
2. Leg die zwei Skills an und hänge sie an den Agenten: [kontext-einpflegen](../../3-wissensbasis/kontext-einpflegen.md) und [kontext-pflege](../../3-wissensbasis/kontext-pflege.md).
3. Gib dem Agenten eine Datei-Integration zum Lesen und Schreiben und eine Tabellen-Integration für Index und Log (zum Beispiel Google Drive und Google Sheets oder SharePoint und Excel).
4. Hast du einen Feedback-Skill: Ändere drei Stellen. Startprotokoll Schritt 3: Ersetze den Teil ab <code>**C**</code> durch den Text unten. Startprotokoll Schritt 4: Streiche „, bei C die Quelle mit Stand-Datum“. Kontext, Zeile Owner: Ersetze „Bei B: der Besitzer dieses Skills. Bei C: Besitzer der Quelle laut deren Kopf.“ durch „Bei B und C: der Besitzer dieses Skills.“
5. Hast du einen Skill, der Notizen anlegt: Füg die „Ergänzung für den Skill, der Notizen anlegt“ ein ([Ergänzung für den Skill, der Notizen anlegt](../../2-skills/ergaenzung-notizen-skill.md)).

```txt
**C** fehlender Skill (Datei: gewünschter Skill-Name). Geht es um veraltetes oder fehlendes Wissen: Diesen Skill beenden und "[✏️ kürzel]-os-kontext-einpflegen" laden.
```

### Schritt 3 · Wissensbasis gemeinsam mit dem Agenten einrichten (10 Minuten)

Führ den Start-Prompt ([Start-Prompt Wissensbasis](../../3-wissensbasis/start-prompt-wissensbasis.md)) in einem neuen Chat im Agenten aus. Er geht Schritt für Schritt mit dir durch den Ordner, stellt immer nur eine Frage und ändert nichts. Du bekommst Tabellen und fertige Köpfe zum Einfügen.

**Den Prompt findest du hier:** [start-prompt-wissensbasis.md](../../3-wissensbasis/start-prompt-wissensbasis.md).

So kommt ein Kopf in eine Datei: Text in einen einfachen Editor kopieren (Windows: Editor, Mac: TextEdit mit „In reinen Text umwandeln“), als name.md speichern und in den Ordner hochladen. Bei einer bestehenden Datei ersetzt du sie durch die neue Version, damit der Link gleich bleibt. Word- oder PDF-Dateien wandelst du vorher mit Prompt W3 um.

Beispiel Langdock: Nach dem Einfügen beim Agenten unter „Ordner“ am Wissensordner auf „Refresh“ klicken. Sonst liest der Agent den Index erst nach dem täglichen Abgleich.

**Fertig bist du, wenn:** der Agent die Testfragen mit der richtigen Datei beantwortet und auf den Satz „Ab sofort gilt ...“ vorschlägt, das einzupflegen. Ab dann läuft die Pflege einmal im Monat mit.

Hakt etwas? Die Tests und Erklärungen stehen in [Technik-Test und Testfälle](../../anleitung/technik-test-und-testfaelle.md).
