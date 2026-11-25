# KI-Betriebssystem

Heute chattet jede Person für sich mit einer KI, und der Nutzen bleibt bei ihr. Ein KI-Betriebssystem macht daraus ein
gemeinsames System: **ein Agent, der eure Abläufe kennt, euer Wissen findet, eure Regeln einhält und aus Feedback
lernt.**

Dieses Repository ist der Bauplan dafür: das Konzept, die Vorlagen und der Weg, es einzurichten. Konkrete Klickwege gibt
es bisher für Langdock.

```mermaid
flowchart LR
    M(["Mensch<br/>gibt das Ziel vor"]) --> A["Agent<br/>nimmt die Aufgabe an"]
    A --> S["Skills<br/>so läuft die Aufgabe ab"]
    S --> W["Wissensbasis<br/>das muss er wissen"]
    S --> G["Governance<br/>das darf er"]
    S --> T["Tools<br/>hier arbeitet er"]
    W --> E(["Ergebnis"])
    G --> E
    T --> E
    E -. "Feedback" .-> L["Lernschleife<br/>ein Mensch gibt frei"]
    L -. "verbessert Skills und Wissen" .-> S
    Z["Automatisierungen<br/>später: startet von selbst"] -.-> A
```

## Sechs Bausteine, sechs Fragen

Jeder Baustein beantwortet eine Frage. Wenn du die sechs Fragen für euer Team beantwortet hast, steht das System.

| | Baustein | Die Frage | Was am Ende steht |
| --- | --- | --- | --- |
| 1 | [Agent](1-agent/README.md) | Wer macht die Arbeit? | ein gemeinsamer Agent mit festen Anweisungen und einem Profil eures Teams |
| 2 | [Skills](2-skills/README.md) | Wie läuft eine Aufgabe ab? | zwei bis drei getestete Anleitungen für Aufgaben, die immer wiederkommen |
| 3 | [Wissensbasis](3-wissensbasis/README.md) | Was muss er dafür wissen? | wenige aktuelle Dateien mit Besitzer und ein Wegweiser dorthin |
| 4 | [Governance](4-governance/README.md) | Was darf er? | ein Handbuch mit Ampel, und auf der Plattform ist abgeschaltet, was er nie tun darf |
| 5 | [Lernschleife](5-lernschleife/README.md) | Wie wird er besser? | ein Feedback-Log und ein fester Termin, an dem ein Mensch die Korrekturen übernimmt |
| 6 | [Automatisierungen](6-automatisierungen/README.md) | Was läuft von selbst? | am Anfang nichts. Erst, was von Hand viele Male zuverlässig lief |

Die Tools im Bild sind kein Baustein, sondern eure eigenen Systeme (Ablage, Tabellen, Mail, CRM). Wie du sie anbindest, steht je Plattform in
[plattformen/](plattformen/README.md).

## Konzept fest, Umsetzung frei

Jede Baustein-Seite trennt zwei Dinge:

- **Das Prinzip** gilt immer, egal auf welcher Plattform und in welcher Größe. Zum Beispiel: „Der Agent ändert nie selbst
  einen Skill. Das macht ein Mensch.“
- **Die Vorlage** ist ein Vorschlag, wie man das Prinzip umsetzt. Sie stammt aus dem DepartmentOS-Kurs von AI FIRST. Du
  darfst sie kürzen, umbenennen oder anders lösen, solange das Prinzip hält. Jede Seite sagt, was du anders machen
  kannst und was auf Langdock gilt.

Was fest ist und was nicht: Fest sind die sechs Bausteine, ihre Prinzipien und das, was jede Baustein-Seite unter
„Bleiben muss“ nennt. Die Vorlagen sind ein Vorschlag. Die
Seiten in [plattformen/](plattformen/README.md) sind eine Hilfe mit Datum: Klickwege und Grenzen ändern sich, und im
Zweifel gilt, was die Plattform zeigt.

Die Vorlagen sprechen von „Abteilung“. Das System funktioniert genauso für eine einzelne Person, ein Team oder die ganze
Firma. Setz ein, was bei dir passt.

## Drei Arten von Dateien

Der Dateiname sagt dir, was du mit einer Datei machst:

| Name beginnt mit | Was es ist | Was du damit machst |
| --- | --- | --- |
| `vorlage-` | ein Text oder eine Tabelle mit ✏️-Stellen | ausfüllen. Das Ergebnis landet in deinem Agenten oder Wissensordner |
| `prompt-` | ein Prompt, der eine Vorlage im Gespräch mit dir ausfüllt. Er enthält die Vorlage schon | in einen Chat kopieren und die Fragen beantworten. Meist ein normaler Chat; wo genau, sagt die erste Zeile der Datei |
| `skill-` | ein fertiger Skill für den Betrieb des Systems | die ✏️-Stellen ausfüllen, als Skill anlegen, an den Agenten hängen |

Zu fast jeder Vorlage gibt es einen Prompt. Meist brauchst du nur den Prompt. Die Vorlage zeigt dir, was dabei
herauskommt.

## Los geht's

**Öffne [Schritt 0: Start hier](0-START-HIER.md).** Dort steht, was du in welcher Reihenfolge tust: zwei Dateien in einen
Chat laden, den Start-Prompt abschicken, der KI folgen. Du brauchst einen Zugang zu einer KI-Plattform mit Agenten, zum Beispiel Langdock.

## Danach: ins Team bringen

Ein Agent, den niemand nutzt, hilft nicht. [VORGEHEN.md](VORGEHEN.md) beschreibt den Weg in den Alltag: welche Abteilung
sich für den Start eignet, welche vier Rollen ein Pilot braucht, wie der Skills-Workshop mit dem Team läuft und wie die
Lernschleife in Gang bleibt.

<details>
<summary>Wo steht ihr heute? Die acht Stufen der KI-Nutzung</summary>

Je höher die Stufe, desto mehr Arbeit übernimmt die KI selbst. Ein KI-Betriebssystem ist Stufe 8.

| Stufe | Name | Was passiert |
| --- | --- | --- |
| 1 | Chat | Du fragst, die KI antwortet |
| 2 | Kontext | Die KI arbeitet mit deinem Wissen |
| 3 | Skills | Die KI arbeitet nach deinen Anweisungen |
| 4 | Integrationen | Die KI arbeitet in deinen Werkzeugen |
| 5 | Agenten | Du delegierst ganze Aufgaben |
| 6 | Geplante Agenten | Aufgaben starten von selbst |
| 7 | Agentische Workflows | Ganze Abläufe laufen durch |
| 8 | Betriebssystem | Das System lernt dazu |

</details>

Lizenz: siehe [LICENSE.md](LICENSE.md).
