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

## Datei für Langdock
Die Datei zum Hochladen in Langdock liegt im Repository: `0-start-hier/einrichtung-langdock.zip`. Der Link in
`0-start-hier/langdock.md` zeigt direkt auf sie (`.../raw/main/0-start-hier/einrichtung-langdock.zip`). Auf der
Notion-Seite „KI-Betriebssystem einrichten“ hängt dieselbe Datei als Anhang (Langdock, Schritt 1), damit sie auch ohne
Zugang zum Repository herunterladbar ist. Nach jeder Änderung an Skills, Konzept, Vorlagen oder `2-werkzeuge/langdock.md`
neu bauen und den Anhang in Notion durch die neue Datei ersetzen (das prüft kein Test):
```
python3 .github/pruefung/baue_zip.py
```
Die Tests werden rot, wenn die ZIP fehlt, nicht zum Stand passt oder ein Link auf die ZIP woandershin zeigt (zum Beispiel
auf einen Release, den es nicht gibt; so am 24.11.2026 passiert). Für Leute ohne Zugang zum Repository geht der Link erst,
wenn das Repository öffentlich ist.

## Tests
```
python3 -m unittest discover -s .github/pruefung
```
