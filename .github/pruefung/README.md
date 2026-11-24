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

## Datei für Langdock und neue Stände
Die Datei zum Hochladen in Langdock (`einrichtung-langdock.zip`) liegt nicht im Repository, damit es dort nur Originale
gibt. `baue_zip.py` baut sie nach `dist/` (von git ausgenommen), und `.github/workflows/release.yml` hängt sie an jeden
veröffentlichten Release. Der Link in `0-start-hier/langdock.md` zeigt immer auf den neuesten Release. Ein Test schlägt an,
sobald wieder eine ZIP im Repository liegt.

So veröffentlichst du einen neuen Stand:
1. `scan.py` mit der privaten Liste laufen lassen (siehe oben), Ergebnis 0 Funde.
2. Auf GitHub: „Releases“ › „Draft a new release“ › neuen Tag anlegen (z. B. `stand-2`) › „Publish release“.
3. Unter „Actions“ warten, bis der Ablauf „Datei zum Hochladen an den Release hängen“ grün ist (etwa eine Minute; so lange
   fehlt die Datei am neuesten Release).
4. Den Download-Link aus `0-start-hier/langdock.md` öffnen: Er muss `einrichtung-langdock.zip` herunterladen. Für Leute ohne
   Zugang zum Repository geht das erst, wenn das Repository öffentlich ist.

## Tests
```
python3 -m unittest discover -s .github/pruefung
```
