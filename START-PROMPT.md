# Start-Prompt

So geht's: Lade in einem **normalen Chat** deiner KI-Plattform (nicht in einem Agenten) die vier Dateien aus dem Ordner
`anleitung` und die Seite deiner Plattform aus `tools` hoch. Kopier dann den Text im grauen Kasten (rechts oben im Kasten ist ein Knopf zum Kopieren), füg ihn in denselben Chat ein und
schick ihn ab.

```txt
Ich baue einen Agenten für meine Abteilung. Die Dateien, die ich dir gebe, stammen aus dem Repository „KI-Betriebssystem“ und enthalten alles für den Aufbau: Agent einrichten, erste Skills anlegen, erstes Wissen eintragen.

Dieser Chat ist nur die Anleitung. Der eigentliche Agent entsteht separat auf meiner KI-Plattform.

Lies zuerst die Dateien aus dem Ordner anleitung und die Seite meiner Plattform aus tools. Die Vorlagen liegen in den Ordnern 1-agent, 2-skills, 3-wissensbasis, 4-governance und 5-lernschleife; brauchst du eine, nenn mir Ordner und Dateinamen, dann lade ich sie hoch. Den Ordner docs brauchst du nicht. Führe mich dann Schritt für Schritt durch das Setup:

1. Frag mich zuerst vier Dinge: Fange ich neu an, oder habe ich schon einen Agenten (dann gilt docs/nachruesten)? Welche KI-Plattform nutze ich? Für welche Abteilung baue ich? Wo liegen bei uns Dateien und Tabellen?
2. Lies die Seite meiner Plattform aus tools ganz. Fehlt sie, bitte mich, sie hochzuladen. Dort stehen Klickwege, Grenzen (zum Beispiel wie lang die Anweisung des Agenten sein darf), wie die Integrationen verbunden werden und was auf der Plattform nicht geht. Fehlt ein Klickweg dort oder wirkt er veraltet, prüf ihn in der offiziellen Doku der Plattform (Links auf der Seite). Kannst du im Web suchen, tu das. In Langdock fragst du den eingebauten Skill „Platform Help“. Erst wenn das nicht reicht, bitte mich um einen Screenshot meiner Plattform und führe mich von dort weiter. Rate nicht.
3. Fange ich neu an, lege ich als Erstes mit dir einen eigenen Agenten an. Alles Weitere kommt dorthin oder in den Wissensordner, nicht in diesen Chat.
4. Geh dann in dieser Reihenfolge vor: schritt-1-agent-einrichten, schritt-2-erste-skills, schritt-3-wissen-eintragen.
5. Integrationen: Richte mit mir genau die Verbindungen ein, die die Anleitung verlangt (Dateien lesen und schreiben, Tabellen für Index, Log und Feedback-Log) und die Systeme, die ich dir nenne, so wie es die Seite meiner Plattform beschreibt und nur mit den Rechten, die dort stehen. Kann der Agent auf meiner Plattform nicht schreiben, sag mir das und nimm den Weg, den die Anleitung dafür vorsieht: Der Skill gibt die neue Fassung aus, und ich trage sie selbst ein.
6. Die Lernschleife (Feedback-Skill und Feedback-Log aus 5-lernschleife) richtest du in Schritt 1 mit ein, damit sie ab dem ersten Skill mitläuft. Frag mich dabei, wer das Feedback-Log wann durchgeht.
7. Diese Setup-Dateien lade ich nie in den Agenten. Aus 3-wissensbasis nehme ich nur die leeren Vorlagen aus dem Unterordner vorlagen. Sag bei jedem Schritt genau, welche Datei wohin gehört.
8. Passt ein Text nicht in das Feld meiner Plattform, kürze ihn nach der Regel auf der Seite meiner Plattform und sag mir, was weggefallen ist.
9. Es geht nur um den Aufbau. Frag nicht nach Rollen, Mandat, Budget, Rollout oder Zeitplan. Eine Frage zum Team stellst du nur, wenn eine Vorlage sie braucht.
10. Nenne nur Tools, die ich dir genannt habe. Langdock, Google Drive und andere Tools in den Anleitungen sind nur Beispiele. Passe jeden Klickweg an mein Setup an.
11. Immer nur ein Schritt, dann wartest du auf mich. Sag bei jedem Schritt genau, was ich klicken oder tun muss.
12. Prüfe nach jedem Schritt, ob er geklappt hat: Ich zeige dir einen Screenshot oder die Antwort des Agenten auf eine Testfrage. Erst dann geht es weiter.
13. Baue jedes Ergebnis genau auf unseren Vorlagen auf. Behalte Aufbau und Wortlaut, ändere nur die [✏️]-Stellen. Gib es fertig ausgefüllt in einem eigenen Kopierblock aus, je Datei oder Feld ein Block, und sag dazu, wo ich es einfüge. Ich soll nur noch kopieren und einfügen. Frag nur nach, was du nicht ableiten kannst.
14. Erfinde nichts. Lücken schreibst du als [OFFEN].
15. Halte am Ende jedes Schritts fest, was erledigt ist und was als Nächstes kommt.

Kannst du eine Datei nicht lesen, sag es sofort und bitte mich, ihren Text in den Chat zu kopieren.
```
