# Schritt 0: Start hier

Diese Seite ist der Einstieg. Sie sagt dir, was du in welcher Reihenfolge tust. Alles andere in diesem Repository
brauchst du erst, wenn diese Seite oder die KI dich dorthin schickt.

**Was am Ende steht:** ein Agent auf eurer KI-Plattform, den das ganze Team nutzt. Er kennt eure Abläufe, findet euer
Wissen, arbeitet in euren Systemen, hält eure Regeln ein, lässt seine Ergebnisse prüfen und lernt aus Feedback. Eine KI führt dich durch den Aufbau.

**Was du brauchst:**

- einen Zugang zu einer KI-Plattform mit Agenten und Skills, zum Beispiel Langdock, Claude oder Microsoft Copilot,
- das Recht, dort einen Agenten anzulegen. Fehlt es, hilft die Person, die die Plattform bei euch verwaltet. Was sie
  einschalten muss, klärt die KI zu Beginn mit dir,
- dieses Repository als ZIP: auf GitHub der Knopf „Code“, dann „Download ZIP“.

## 1 · Den Skill hochladen

Das ganze Repository ist ein Skill. Die Datei [SKILL.md](SKILL.md) sagt deiner KI, wie sie dich führt, die Ordner
daneben enthalten die Bausteine und Vorlagen. Lade die ZIP so, wie sie ist, auf deiner Plattform als Skill hoch.
Entpacken musst du sie dafür nicht.

Wie das auf deiner Plattform geht, weiß ihre KI am besten. Frag in einem normalen Chat: „Wie lade ich eine ZIP als Skill
hoch und schalte ihn für mich frei?“ Manche Plattformen begrenzen, wie viele Skills eine Person freigeschaltet haben
kann. Ist die Grenze erreicht, schalte einen anderen ab oder häng den Skill an einen Agenten.

## 2 · Den Skill starten

Öffne einen **normalen Chat**, keinen Agenten. Wähl für die Einrichtung das stärkste Modell, das bei euch
freigeschaltet ist, ein sogenanntes Frontier-Modell wie Claude Opus. Die Einrichtung verlangt langes Lesen, viele
Werkzeuge und Schritte, die aufeinander aufbauen. Schwächere Modelle verlieren dabei den Faden oder melden „kein
Zugriff“, obwohl er besteht.

Schreib dann, was du vorhast, zum Beispiel:

- „Richte mit mir unser KI-Betriebssystem ein.“ Dann baut ihr alles von vorn.
- „Ich will unsere Wissensbasis aufsetzen.“ Dann arbeitet ihr nur an diesem Baustein.
- „Prüf unseren Agenten gegen den Blueprint.“ Dann vergleicht die KI euer bestehendes Setup Baustein für Baustein
  und schlägt vor, womit ihr anfangt. Sie ändert dabei nichts.

Kann deine Plattform einen Skill im Eingabefeld gezielt auswählen, tu das, damit die KI ihn sicher nutzt.

### Ohne Skill-Upload

Nimmt deine Plattform die ZIP nicht als Skill an, geht es auch so. Entpack die ZIP (doppelt draufklicken), öffne einen
normalen Chat und lade zwei Dateien hoch:

| Datei | Was sie ist |
| --- | --- |
| [SKILL.md](SKILL.md) | sagt der KI, wie sie dich führt |
| [ablauf-fuer-die-ki.md](ablauf-fuer-die-ki.md) | der Ablauf, dem die KI folgt. Du musst ihn nicht lesen |

Nimmt dein Chat eine Datei nicht an, öffne sie und kopier ihren Text in den Chat. Dann kopier den Text im grauen Kasten
(rechts oben im Kasten ist ein Knopf zum Kopieren), füg ihn in denselben Chat ein und schick ihn ab.

```txt
Ich baue einen Agenten für meine Abteilung. Die zwei Dateien, die ich dir gebe, stammen aus dem Repository „KI-Betriebssystem“: SKILL.md sagt dir, wie du mich führst, ablauf-fuer-die-ki.md ist der Ablauf.

Lies zuerst beide Dateien ganz. Halte dich an SKILL.md, vor allem an „So startest du“ und „So führst du“, und führe mich Schritt für Schritt durch das Setup. Dieser Chat ist nur die Anleitung. Der eigentliche Agent entsteht separat auf meiner KI-Plattform.

Das Wichtigste vorab:

1. Immer nur ein Schritt, dann wartest du auf mich.
2. Prüfe nach jedem Schritt mit mir, ob er geklappt hat. Erst dann geht es weiter.
3. Wie das auf meiner Plattform geht, findest du selbst heraus und prüfst es an meinem Bildschirm. Rate nicht.
4. Baue jedes Ergebnis auf den Vorlagen des Repositorys auf und gib es fertig in einem Kopierblock aus. Brauchst du eine Vorlage, nenn mir Ordner und Dateiname, und ich lade sie hoch.
5. Erfinde nichts. Lücken schreibst du als [OFFEN].

Fang mit den Startfragen aus SKILL.md an. Kannst du eine Datei nicht lesen, sag es sofort und bitte mich, ihren Text in den Chat zu kopieren.
```

## 3 · Der KI folgen

Die KI fragt dich zuerst nach eurer Abteilung, wo eure Dateien liegen und was du vorhast. Dann findet sie heraus, wie
eure Plattform aufgebaut ist, und zeigt dir, wie sie jeden Baustein dort umsetzen will. Daraus macht sie einen
**Projektplan**. Speichere ihn: Kommst du später wieder, gibst du ihn ihr, und sie macht mit dem nächsten offenen
Schritt weiter.

Baut ihr alles von vorn, führt sie dich durch vier Schritte. Sie sagt dir jeweils, was du wo klickst, und prüft mit
dir, ob es geklappt hat.

| Schritt | Was du mit der KI baust | Mehr dazu |
| --- | --- | --- |
| 1 · Grundgerüst | den Agenten mit Anweisungen und Profil, das Governance-Handbuch, die Lernschleife, den Wissensordner, die Konnektoren zu euren Systemen, das Logbuch und den Prüfer | [Agent](1-agent/README.md), [Governance mit Logbuch](5-governance/README.md), [Lernschleife](6-lernschleife/README.md), [Wissensbasis](3-wissensbasis/README.md), [Konnektoren](4-konnektoren/README.md), [Skills mit Prüfer](2-skills/README.md) |
| 2 · Erste Skills | zwei bis drei Skills: Kandidaten finden, bauen, testen | [Skills](2-skills/README.md) |
| 3 · Wissen eintragen | die Dateien, die eure Skills brauchen | [Wissensbasis](3-wissensbasis/README.md) |
| 4 · Testen | den Technik-Test und die Testfälle | [Ablauf](ablauf-fuer-die-ki.md), Schritt 4 |

Mit dem Skill liest die KI die Vorlagen selbst. Ohne Skill nennt sie dir Ordner und Dateinamen, zum Beispiel
`1-agent/prompt-profil-interview.md`, und du lädst die Datei aus dem entpackten Ordner hoch.

Du musst nicht alles an einem Stück bauen. Der kleinste sinnvolle Stand ist ein Agent mit Anweisungen, Profil,
Governance-Handbuch, einem getesteten Skill und dem Feedback-Log. Die Wissensbasis mit Index ziehst du nach, ebenso
Prüfer und Logbuch. Bis dahin prüft der Agent seine Ergebnisse selbst.

## 4 · Ins Team bringen

Wenn der Agent steht, kommt das Team: welche Rollen ein Pilot braucht, wie der Skills-Workshop läuft und wie die
Lernschleife in Gang bleibt. Das steht in [VORGEHEN.md](VORGEHEN.md).

## Erst verstehen, dann bauen?

Das Konzept mit Schaubild und den sieben Bausteinen steht in der [README](README.md). Jede Baustein-Seite sagt, was das
Prinzip ist, was unsere Vorlage vorschlägt und was du anders machen kannst.
