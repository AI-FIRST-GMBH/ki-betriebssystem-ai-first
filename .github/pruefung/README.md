# Prüftor vor jeder Veröffentlichung

Dieses Repository ist öffentlich. Bevor ein neuer Stand veröffentlicht wird, prüft `scan.py`, ob sensible Daten oder
kaputte Verweise darin stehen. Dieselbe Prüfung läuft bei jedem Push automatisch (`.github/workflows/pruefen.yml`).

## So lässt du es laufen
Aus dem Hauptordner des Repositorys:
```
python3 .github/pruefung/scan.py
```
Vor jeder Veröffentlichung zusätzlich mit der privaten Liste:
```
python3 .github/pruefung/scan.py --liste <pfad-zur-privaten-liste.json>
```
Ergebnis: je Fund eine Zeile `datei:zeile: Art: Ausschnitt`, am Ende die Zahl der Funde. Exit-Code 0 heißt sauber.

## Was geprüft wird
Notion-IDs und -Adressen, Slack-Webhooks, IDs von Routinen, Mailadressen (außer Domains auf `.example`), Geldbeträge,
IBAN, Telefonnummern und relative Links ohne Ziel. Platzhalter-Links in Großbuchstaben (z. B. `DATEI.md`) zählen nicht.

## Die private Liste
Eine JSON-Datei mit Begriffen, die nie öffentlich werden dürfen, etwa Namen von Personen, Kunden, internen Kanälen oder
Produkten:
```
{"begriffe": ["Name 1", "Name 2"], "muster": ["#intern-\\w+"]}
```
Die Liste liegt **nicht** in diesem Repository, weil sie selbst verraten würde, was geschützt werden soll. Sie liegt bei den
Personen, die neue Stände veröffentlichen.

## Ausnahmen
Ist ein Treffer nachweislich harmlos, kann die Zeile den Kommentar `scan: erlaubt` tragen. Sparsam nutzen.

## Das Repository ist der Einrichtungs-Skill
Die Datei zum Hochladen ist das Repository selbst als ZIP, so wie GitHub es baut („Code“ › „Download ZIP“, Link in
`0-start-hier/langdock.md`). Die `SKILL.md` im Hauptordner macht sie zum Skill, und alle Dateien, die er liest, liegen
daneben. Was nicht hineingehört (dieser Ordner, Git-Dateien, die Prüffälle), nimmt `.gitattributes` aus. Eine eigens gebaute
Kopie gibt es nicht. `pruefe_download.py` baut die ZIP wie GitHub und prüft sie gegen die Regeln von Langdock:
```
python3 .github/pruefung/pruefe_download.py
python3 .github/pruefung/pruefe_download.py --zip <von GitHub heruntergeladene ZIP>
```
Gibt jemand die ZIP außerhalb von GitHub weiter (etwa als Anhang an einer Anleitung), ist das eine Kopie: Nach jeder
Änderung neu herunterladen und ersetzen. Das prüft kein Test. Für Leute ohne Zugang zum Repository geht der Link in der
Anleitung erst, wenn das Repository öffentlich ist.

## Tests
```
python3 -m unittest discover -s .github/pruefung
```
