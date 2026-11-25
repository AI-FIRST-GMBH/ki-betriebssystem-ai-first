# Prüftor vor jeder Veröffentlichung

Bevor ein neuer Stand veröffentlicht wird, prüft `scan.py`, ob sensible Daten oder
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

## Aufbau des Repositorys
`test_struktur.py` hält die Ordnung fest: Jeder Baustein-Ordner hat eine README mit denselben vier Abschnitten, jede
weitere Datei beginnt mit `vorlage-`, `prompt-` oder `skill-` und ist in der README verlinkt, und ein Prompt enthält seine
Vorlage wortgleich. Änderst du eine Vorlage, ändere denselben Text im zugehörigen Prompt.

## Befunde aus dem Testlauf in Langdock
`LangdockTest` in `test_struktur.py` hält drei Berichtigungen vom 24.11.2026 fest: Der Weg zum neuen Skill heißt überall
„Plugins“ › „Erstellen“ › „Skill“, Schritt 0 und die Langdock-Seite nennen die Modellwahl, und im Kopf einer Vorlage steht
kein festes Datum.

## Der Ablauf gehört der KI
`AblaufTest` hält fest: `ablauf-fuer-die-ki.md` spricht die KI an und trägt ihre Regeln („So führst du“), der
Start-Prompt verweist nur darauf. Der Ablauf nennt keine Plattform beim Namen, sondern je Abschnitt den Abschnitt der
Plattform-Seite. Deshalb haben beide Plattform-Seiten dieselben Abschnitte in derselben Reihenfolge, und jeder Abschnitt,
den der Ablauf nennt, muss es auf beiden geben.

## Behobene Widersprüche
`WiderspruchTest` führt die Widersprüche, die die Prüfung vom 24.11.2026 gefunden hat, als Liste: Datei, Wortlaut,
Grund. Kommt ein Wortlaut zurück, wird der Test rot. Er hält außerdem fest, dass es die Copilot-Seite vorerst nicht gibt und nichts auf sie verweist. Kommt sie
als eigene, geprüfte Seite zurück, entfällt dieser Test. Die Tore für Plattform-Seiten gelten für jede Datei im Ordner
`plattformen` außer der Übersicht, also auch für künftige.

## Schnitt nach dem Audit
`SchnittTest` hält drei Entscheidungen vom 24.11.2026 fest: Im Text für Nutzer stehen keine Arbeitsspuren (Prüfdaten,
Testberichte, Commits), nummerierte Schritte hat nur `ablauf-fuer-die-ki.md`, und die Plattform-Seiten sammeln offene
Punkte im letzten Abschnitt „Noch offen“ statt als Marken im Text. Das Changelog liegt in `.github/CHANGELOG.md`.

## Nicht im Download
Dieser Ordner und die Git-Dateien bleiben beim Herunterladen als ZIP weg (`.gitattributes`, `export-ignore`). Auf GitHub
läuft die Prüfung unverändert. Ein Test baut den Download nach und wird rot, wenn dort Pflege-Dateien auftauchen.

## Tests
```
python3 -m unittest discover -s .github/pruefung
```
