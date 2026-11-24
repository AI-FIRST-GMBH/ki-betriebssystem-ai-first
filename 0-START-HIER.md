# Schritt 0: Start hier

Diese Seite ist der Einstieg. Sie sagt dir, was du in welcher Reihenfolge tust. Alles andere in diesem Repository
brauchst du erst, wenn diese Seite oder die KI dich dorthin schickt.

**Was am Ende steht:** ein Agent auf eurer KI-Plattform, den das ganze Team nutzt. Er kennt eure Abläufe, findet euer
Wissen, hält eure Regeln ein und lernt aus Feedback. Eine KI führt dich durch den Aufbau.

**Was du brauchst:**

- einen Zugang zu Langdock oder Microsoft Copilot. Durchgespielt ist der Weg bisher nur mit Langdock. Die Copilot-Seite
  ist aus der Doku zusammengestellt und nennt oben ihre bekannten Lücken,
- das Recht, dort einen Agenten anzulegen. Fehlt es, hilft die Person, die die Plattform bei euch verwaltet. Was sie
  einschalten muss, steht auf der Seite deiner Plattform unter „Vorher klären (Admin)“,
- dieses Repository entpackt auf deinem Rechner: auf GitHub „Code“ › „Download ZIP“, dann doppelt auf die ZIP klicken.

## 1 · Zwei Dateien hochladen

Öffne auf deiner Plattform einen **normalen Chat**, keinen Agenten. Wähl dort das stärkste Modell, das bei euch
freigeschaltet ist. In Langdock stellst du es am Knopf „Auto“ neben dem Eingabefeld um.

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

Lies zuerst beide Dateien ganz. Der Ablauf ist an dich gerichtet: Halte dich an seinen Abschnitt „So führst du“ und führe mich Schritt für Schritt durch das Setup. Dieser Chat ist nur die Anleitung. Der eigentliche Agent entsteht separat auf meiner KI-Plattform.

Das Wichtigste vorab:

1. Immer nur ein Schritt, dann wartest du auf mich.
2. Prüfe nach jedem Schritt mit mir, ob er geklappt hat. Erst dann geht es weiter.
3. Klickwege nimmst du von der Seite meiner Plattform. Rate nicht.
4. Baue jedes Ergebnis auf den Vorlagen des Repositorys auf und gib es fertig in einem Kopierblock aus. Brauchst du eine Vorlage, nenn mir Ordner und Dateiname, und ich lade sie hoch.
5. Erfinde nichts. Lücken schreibst du als [OFFEN].

Fang mit den zwei Startfragen aus dem Ablauf an. Kannst du eine Datei nicht lesen, sag es sofort und bitte mich, ihren Text in den Chat zu kopieren.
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
