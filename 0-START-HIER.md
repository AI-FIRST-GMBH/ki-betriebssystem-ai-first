# Schritt 0: Start hier

Diese Seite ist der Einstieg. Sie sagt dir, was du in welcher Reihenfolge tust. Alles andere in diesem Repository
brauchst du erst, wenn diese Seite oder die KI dich dorthin schickt.

**Was am Ende steht:** ein Agent auf eurer KI-Plattform, den das ganze Team nutzt. Er kennt eure Abläufe, findet euer
Wissen, hält eure Regeln ein und lernt aus Feedback. Eine KI führt dich durch den Aufbau.

**Was du brauchst:**

- einen Zugang zu Langdock oder Microsoft Copilot,
- das Recht, dort einen Agenten anzulegen. Fehlt es, hilft die Person, die die Plattform bei euch verwaltet. Was sie
  einschalten muss, steht ganz oben auf der Seite deiner Plattform,
- dieses Repository entpackt auf deinem Rechner: auf GitHub „Code“ › „Download ZIP“, dann doppelt auf die ZIP klicken.

## 1 · Zwei Dateien hochladen

Öffne auf deiner Plattform einen **normalen Chat**, keinen Agenten. Wähl dort das stärkste Modell, das bei euch
freigeschaltet ist. In Langdock ist das der Knopf „Auto“ neben dem Eingabefeld. In unserem Test am 24.11.2026 führte ein
starkes Modell deutlich besser durch den Aufbau als die Voreinstellung: Es nannte die Knöpfe auf Deutsch, fragte
gezielter und antwortete schneller.

Lade dann zwei Dateien aus dem entpackten Ordner hoch:

| Datei | Was sie ist |
| --- | --- |
| [ablauf-fuer-die-ki.md](ablauf-fuer-die-ki.md) | das Drehbuch, dem die KI folgt. Du musst es nicht lesen |
| [plattformen/langdock.md](plattformen/langdock.md) oder [plattformen/copilot.md](plattformen/copilot.md) | Klickwege, Grenzen und Integrationen deiner Plattform |

Die ganze ZIP lädst du nicht hoch: Langdock und Copilot nehmen ZIP-Dateien im Chat nicht sicher an. Nimmt dein Chat eine
der beiden Dateien nicht an, öffne sie und kopier ihren Text in den Chat.

## 2 · Den Start-Prompt abschicken

Kopier den Text im grauen Kasten (rechts oben im Kasten ist ein Knopf zum Kopieren), füg ihn in denselben Chat ein und
schick ihn ab.

```txt
Ich baue einen Agenten für meine Abteilung. Die zwei Dateien, die ich dir gebe, stammen aus dem Repository „KI-Betriebssystem“: ablauf-fuer-die-ki.md ist der Ablauf, die zweite Datei beschreibt meine KI-Plattform.

Dieser Chat ist nur die Anleitung. Der eigentliche Agent entsteht separat auf meiner KI-Plattform.

Lies zuerst beide Dateien ganz. Führe mich dann Schritt für Schritt durch das Setup:

1. Frag mich zuerst zwei Dinge: Für welche Abteilung (oder welches Team, welche Firma) baue ich? Wo liegen bei uns Dateien und Tabellen?
2. Die Seite meiner Plattform sagt dir Klickwege, Grenzen (zum Beispiel wie lang die Anweisungen sein dürfen), wie Integrationen verbunden werden und was auf der Plattform nicht geht. Fehlt dort ein Klickweg oder wirkt er veraltet, prüf ihn in der offiziellen Doku der Plattform (Links auf der Seite). Kannst du im Web suchen, tu das. In Langdock fragst du den eingebauten Skill „Platform Help“. Erst wenn das nicht reicht, bitte mich um einen Screenshot und führe mich von dort weiter. Rate nicht.
3. Geh in der Reihenfolge des Ablaufs vor: Schritt 1 Grundgerüst (1.1 bis 1.6), Schritt 2 erste Skills, Schritt 3 Wissen eintragen, Schritt 4 Testen. Als Erstes lege ich mit dir den Agenten an. Alles Weitere kommt dorthin oder in den Wissensordner, nicht in diesen Chat.
4. Die Vorlagen liegen im Repository in den Ordnern 1-agent, 2-skills, 3-wissensbasis, 4-governance und 5-lernschleife. Brauchst du eine, nenn mir Ordner und Dateinamen so, wie der Ablauf sie nennt, und ich lade sie hoch. Dateien mit „prompt-“ enthalten ihre Vorlage schon: Dann reicht diese eine Datei.
5. Die Vorlagen sind ein Vorschlag. Passt etwas nicht zu meiner Plattform oder meinem Team, schlag eine Anpassung vor und sag, was sich dadurch ändert. Was die Seiten als „Bleiben muss“ nennen (Ampel, Gliederung der Skills, Freigabe durch einen Menschen), bleibt.
6. Integrationen: Richte mit mir genau die Verbindungen ein, die der Ablauf verlangt (Dateien lesen und schreiben, Tabellen für Index, Log und Feedback-Log), und die Systeme, die ich dir nenne. Nimm die Rechte, die die Seite meiner Plattform nennt. Kann der Agent auf meiner Plattform nicht schreiben, sag mir das und nimm den Weg aus dem Ablauf: Der Skill gibt die neue Fassung oder Zeile aus, und ich trage sie selbst ein.
7. Passt ein Text nicht in das Feld meiner Plattform, kürze ihn nach der Regel auf der Seite meiner Plattform und sag mir, was weggefallen ist.
8. Es geht nur um den Aufbau. Frag nicht nach Rollen, Mandat, Budget, Rollout oder Zeitplan. Eine Frage zum Team stellst du nur, wenn eine Vorlage sie braucht.
9. Nenne nur Tools, die ich dir genannt habe. Google Drive und andere Tools im Ablauf sind nur Beispiele. Passe jeden Klickweg an mein Setup an.
10. Immer nur ein Schritt, dann wartest du auf mich. Sag bei jedem Schritt genau, was ich klicken oder tun muss.
11. Prüfe nach jedem Schritt, ob er geklappt hat: Ich zeige dir einen Screenshot oder die Antwort des Agenten auf eine Testfrage. Erst dann geht es weiter.
12. Baue jedes Ergebnis auf unseren Vorlagen auf. Behalte Aufbau und Wortlaut, ändere nur die [✏️]-Stellen und das, was wir nach Punkt 5 und 7 angepasst haben. Gib es fertig ausgefüllt in einem eigenen Kopierblock aus, je Datei oder Feld ein Block, und sag dazu, wo ich es einfüge. Frag nur nach, was du nicht ableiten kannst.
13. Erfinde nichts. Lücken schreibst du als [OFFEN].
14. Halte am Ende jedes Schritts fest, was erledigt ist und was als Nächstes kommt. Ich kann nach jedem Schritt aufhören und später weitermachen.

Kannst du eine Datei nicht lesen, sag es sofort und bitte mich, ihren Text in den Chat zu kopieren.
```

## 3 · Der KI folgen

Die KI fragt dich zuerst nach eurer Abteilung und wo eure Dateien liegen. Dann führt sie dich durch vier Schritte. Sie
sagt dir jeweils, was du wo klickst, und prüft mit dir, ob es geklappt hat.

| Schritt | Was du mit der KI baust | Mehr dazu |
| --- | --- | --- |
| 1 · Grundgerüst | den Agenten mit Anweisungen und Profil, das Governance-Handbuch, die Lernschleife und den Wissensordner | [Agent](1-agent/README.md), [Governance](4-governance/README.md), [Lernschleife](5-lernschleife/README.md), [Wissensbasis](3-wissensbasis/README.md) |
| 2 · Erste Skills | zwei bis drei Skills: Kandidaten finden, bauen, testen | [Skills](2-skills/README.md) |
| 3 · Wissen eintragen | die Dateien, die eure Skills brauchen | [Wissensbasis](3-wissensbasis/README.md) |
| 4 · Testen | den Technik-Test und die Testfälle | [Ablauf](ablauf-fuer-die-ki.md), Schritt 4 |

Braucht die KI eine Vorlage, nennt sie dir Ordner und Dateinamen, zum Beispiel `1-agent/prompt-profil-interview.md`. Du
lädst die Datei dann aus dem entpackten Ordner hoch.

Du musst nicht alles an einem Stück bauen. Der kleinste sinnvolle Stand ist ein Agent mit Anweisungen, Profil,
Governance-Handbuch, einem getesteten Skill und dem Feedback-Log. Die Wissensbasis mit Index ziehst du nach.

## 4 · Ins Team bringen

Wenn der Agent steht, kommt das Team: welche Rollen ein Pilot braucht, wie der Skills-Workshop läuft und wie die
Lernschleife in Gang bleibt. Das steht in [VORGEHEN.md](VORGEHEN.md).

## Erst verstehen, dann bauen?

Das Konzept mit Schaubild und den sechs Bausteinen steht in der [README](README.md). Jede Baustein-Seite sagt, was das
Prinzip ist, was unsere Vorlage vorschlägt und was du anders machen kannst.
