# Prüftor vor jeder Veröffentlichung

Nur für die Pflege dieses Repositorys. Für die Einrichtung brauchst du diesen Ordner nicht.

Bevor ein neuer Stand veröffentlicht wird, prüft `scan.py`, ob sensible Daten oder
kaputte Verweise darin stehen. Sie läuft vor jedem Push von Hand.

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
`test_struktur.py` hält die Ordnung fest: Es gibt sieben Baustein-Ordner in der Reihenfolge der Akademie (Agent,
Skills, Wissensbasis, Konnektoren, Governance, Lernschleife, Automatisierungen; Entscheidung 02.12.2026), jeder steht
in der README-Übersicht und
(außer den Automatisierungen) in Schritt 0. Jeder Baustein-Ordner hat eine README mit denselben vier Abschnitten, jede
weitere Datei beginnt mit `vorlage-`, `prompt-` oder `skill-` und ist in der README verlinkt, und ein Prompt enthält seine
Vorlage wortgleich. Änderst du eine Vorlage, ändere denselben Text im zugehörigen Prompt.

## Keine Klickwege
`KlickwegTest` hält die Entscheidung vom 26.11.2026 fest: Im Repository stehen keine Klickwege, weil sie in Wochen
veralten. Es gibt keinen Ordner `plattformen`, und im Text für Nutzer steht kein Menüweg mit „›“. `SKILL.md` hat die
Abschnitte „Die Plattform übersetzen“ und „Der Projektplan“, die Vorlage des Projektplans enthält jeden Abschnitt und
jeden Schritt des Ablaufs, und jede Baustein-Seite sagt unter „Auf deiner Plattform“, was die KI klärt, samt
Rückfallebene. `VersprechenTest` prüft, dass README und `SKILL.md` das sagen und dass „Was immer bleibt“ die Sätze
„Bleiben muss“ der Baustein-Seiten wortgleich trägt.

## Der Ablauf gehört der KI
`SkillTest` hält fest: Das Repository ist ein Skill. `SKILL.md` hat einen gültigen Kopf (Name gleich dem Ordner der
GitHub-ZIP, Beschreibung höchstens 1.024 Zeichen), bleibt unter 20.000 Zeichen und 500 Zeilen, nennt jeden Baustein
in den Modus-Tabellen, die Beschreibung nennt alle drei Modi, und jeder Pfad darin existiert.

`AblaufTest` hält fest: `SKILL.md` spricht die KI an und trägt ihre Regeln („So führst du“), der Start-Prompt verweist
nur darauf. Der Ablauf nennt keine Plattform beim Namen, sondern je Abschnitt eine Zeile der Übersetzungstabelle, und
jede dieser Zeilen gibt es in der Vorlage des Projektplans.

## Behobene Widersprüche
`WiderspruchTest` führt die Widersprüche, die die Prüfung vom 24.11.2026 gefunden hat, als Liste: Datei, Wortlaut,
Grund. Kommt ein Wortlaut zurück, wird der Test rot. `VorlagenTest` hält fest, dass im Kopf einer Vorlage kein festes
Datum steht.

## Schnitt nach dem Audit
`SchnittTest` hält zwei Entscheidungen vom 24.11.2026 fest: Im Text für Nutzer stehen keine Arbeitsspuren (Prüfdaten,
Testberichte, Commits), und nummerierte Schritte hat nur `ablauf-fuer-die-ki.md`. Was sich wann geändert hat, steht
in den Commit-Nachrichten. Ein Changelog liegt nicht im Repository.

## Nicht im Download
Dieser Ordner und die Git-Dateien bleiben beim Herunterladen als ZIP weg (`.gitattributes`, `export-ignore`). Auf GitHub
läuft die Prüfung unverändert. Ein Test baut den Download nach und wird rot, wenn dort Pflege-Dateien auftauchen.

## Tests
```
python3 -m unittest discover -s .github/pruefung
```
