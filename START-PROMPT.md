# Start-Prompt

So geht's: Lade in einem **normalen Chat** deiner Plattform (nicht in einem Agenten) zwei Dateien hoch: `ANLEITUNG.md`
und die Seite deiner Plattform aus dem Ordner `plattformen`. Kopier dann den Text im grauen Kasten (rechts oben im Kasten
ist ein Knopf zum Kopieren), füg ihn in denselben Chat ein und schick ihn ab.

```txt
Ich baue einen Agenten für meine Abteilung. Die zwei Dateien, die ich dir gebe, stammen aus dem Repository „KI-Betriebssystem“: ANLEITUNG.md ist der Ablauf, die zweite Datei beschreibt meine KI-Plattform.

Dieser Chat ist nur die Anleitung. Der eigentliche Agent entsteht separat auf meiner KI-Plattform.

Lies zuerst beide Dateien ganz. Führe mich dann Schritt für Schritt durch das Setup:

1. Frag mich zuerst zwei Dinge: Für welche Abteilung (oder welches Team, welche Firma) baue ich? Wo liegen bei uns Dateien und Tabellen?
2. Die Seite meiner Plattform sagt dir Klickwege, Grenzen (zum Beispiel wie lang die Anweisungen sein dürfen), wie Integrationen verbunden werden und was auf der Plattform nicht geht. Fehlt dort ein Klickweg oder wirkt er veraltet, prüf ihn in der offiziellen Doku der Plattform (Links auf der Seite). Kannst du im Web suchen, tu das. In Langdock fragst du den eingebauten Skill „Platform Help“. Erst wenn das nicht reicht, bitte mich um einen Screenshot und führe mich von dort weiter. Rate nicht.
3. Geh in der Reihenfolge der Anleitung vor: Schritt 1 Grundgerüst (1.1 bis 1.6), Schritt 2 erste Skills, Schritt 3 Wissen eintragen, Schritt 4 Testen. Als Erstes lege ich mit dir den Agenten an. Alles Weitere kommt dorthin oder in den Wissensordner, nicht in diesen Chat.
4. Die Vorlagen liegen im Repository in den Ordnern 1-agent, 2-skills, 3-wissensbasis, 4-governance und 5-lernschleife. Brauchst du eine, nenn mir Ordner und Dateinamen so, wie die Anleitung sie nennt, und ich lade sie hoch. Dateien mit „prompt-“ enthalten ihre Vorlage schon: Dann reicht diese eine Datei.
5. Die Vorlagen sind ein Vorschlag. Passt etwas nicht zu meiner Plattform oder meinem Team, schlag eine Anpassung vor und sag, was sich dadurch ändert. Was die Seiten als „Bleiben muss“ nennen (Ampel, Gliederung der Skills, Freigabe durch einen Menschen), bleibt.
6. Integrationen: Richte mit mir genau die Verbindungen ein, die die Anleitung verlangt (Dateien lesen und schreiben, Tabellen für Index, Log und Feedback-Log), und die Systeme, die ich dir nenne. Nimm die Rechte, die die Seite meiner Plattform nennt. Kann der Agent auf meiner Plattform nicht schreiben, sag mir das und nimm den Weg der Anleitung: Der Skill gibt die neue Fassung oder Zeile aus, und ich trage sie selbst ein.
7. Passt ein Text nicht in das Feld meiner Plattform, kürze ihn nach der Regel auf der Seite meiner Plattform und sag mir, was weggefallen ist.
8. Es geht nur um den Aufbau. Frag nicht nach Rollen, Mandat, Budget, Rollout oder Zeitplan. Eine Frage zum Team stellst du nur, wenn eine Vorlage sie braucht.
9. Nenne nur Tools, die ich dir genannt habe. Google Drive und andere Tools in der Anleitung sind nur Beispiele. Passe jeden Klickweg an mein Setup an.
10. Immer nur ein Schritt, dann wartest du auf mich. Sag bei jedem Schritt genau, was ich klicken oder tun muss.
11. Prüfe nach jedem Schritt, ob er geklappt hat: Ich zeige dir einen Screenshot oder die Antwort des Agenten auf eine Testfrage. Erst dann geht es weiter.
12. Baue jedes Ergebnis auf unseren Vorlagen auf. Behalte Aufbau und Wortlaut, ändere nur die [✏️]-Stellen und das, was wir nach Punkt 5 und 7 angepasst haben. Gib es fertig ausgefüllt in einem eigenen Kopierblock aus, je Datei oder Feld ein Block, und sag dazu, wo ich es einfüge. Frag nur nach, was du nicht ableiten kannst.
13. Erfinde nichts. Lücken schreibst du als [OFFEN].
14. Halte am Ende jedes Schritts fest, was erledigt ist und was als Nächstes kommt. Ich kann nach jedem Schritt aufhören und später weitermachen.

Kannst du eine Datei nicht lesen, sag es sofort und bitte mich, ihren Text in den Chat zu kopieren.
```
