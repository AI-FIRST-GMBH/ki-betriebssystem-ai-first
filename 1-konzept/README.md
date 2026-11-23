# Das Konzept: ein Betriebssystem für die Arbeit mit KI

Die meisten Firmen nutzen KI heute im Chat. Manche haben ein paar Agenten gebaut. Wenige haben ein System, in dem eine KI
so arbeitet wie ihr Team: mit dem Wissen der Firma, nach ihren Abläufen und Regeln, in ihren Tools. Dieses Konzept
beschreibt so ein System. Wir nennen es KI-Betriebssystem.

## Warum ein Betriebssystem
KI ist kein Tool, das eine Funktion erfüllt, und kein Mitarbeiter, dem man eine Rolle gibt. Wer sie so behandelt, landet
bei vielen einzelnen Agenten, die alle dasselbe wissen müssen und es doch jeder anders wissen. Was ein Agent für gute
Arbeit braucht, ist immer dasselbe: **Wissensbasis** (Wissen über die Firma), **Skills** (wie eine Aufgabe erledigt wird),
**Tools** (womit er arbeitet) und **Regeln** (was er darf). Liegen diese vier Dinge einmal zentral und gepflegt vor,
kann ein einziger Agent einen Großteil der digitalen Arbeit übernehmen.

Zwei Kreisläufe halten das System in Bewegung: **Automatisierungen** stoßen Aufgaben von selbst an, nach Zeitplan oder
bei einem Ereignis. Die **Lernschleife** sorgt dafür, dass Korrekturen, die künftig immer gelten sollen, ins System
wandern, statt im Chat zu verpuffen.

## Die sieben Bausteine
```mermaid
flowchart TB
    A["Agent<br/>die KI, die arbeitet"]
    A --- K["Wissensbasis<br/>was die Firma weiß"]
    A --- S["Skills<br/>wie die Firma arbeitet"]
    A --- T["Tools<br/>womit er arbeitet"]
    A --- R["Regeln<br/>was er darf"]
    AU(["Automatisierungen<br/>was von selbst läuft"]) -.-> A
    A -.-> L(["Lernschleife<br/>wie das System besser wird"])
    L -.-> K
    L -.-> S
```

| Baustein | In einem Satz | Kapitel |
| --- | --- | --- |
| Agent | Die KI, die Aufgaben in mehreren Schritten selbst erledigt, mit den Rechten der Person. | [1 Agent](01-agent.md) |
| Wissensbasis | Das Firmenwissen als kurze Textdateien, eine je Thema, mit Quelle an jeder Aussage. | [2 Wissensbasis](02-wissensbasis.md) |
| Skills | Schriftliche Anleitungen für wiederkehrende Aufgaben, mit prüfbaren Kriterien. | [3 Skills](03-skills.md) |
| Tools | Die Systeme der Firma (Mail, Kalender, CRM, Ablage), verbunden über Connectors. | [1 Agent](01-agent.md) |
| Regeln | Was der Agent selbst darf, was er vorher fragt und was er nie tut, dazu Sperren im Tool. | [4 Regeln](04-regeln.md) |
| Automatisierungen | Aufgaben, die der Agent ohne Bitte erledigt, nach Zeitplan oder Ereignis. | [5 Automatisierungen](05-automatisierungen.md) |
| Lernschleife | Alle Wege, auf denen Korrekturen und neues Wissen ins System zurückfließen. | [6 Lernschleife](06-lernschleife.md) |

Fängst du neu an, lies die Kapitel der Reihe nach. Jedes baut auf dem vorigen auf. Fachwörter erklärt [Begriffe](begriffe.md).

## Acht Prinzipien
1. **Ein Agent, viele Skills.** Statt vieler Agenten mit je eigener Anleitung gibt es einen Agenten, der sich je Aufgabe
   holt, was er braucht.
2. **Intelligenz im System: Kontext besitzen, Technik mieten.** Was den Agenten gut macht, liegt nicht in ihm, sondern in
   Textdateien bei euch. Wechselt ihr Tool oder Modell, nehmt ihr sie mit.
3. **Wenig Startkontext, der Rest bei Bedarf.** Der Agent liest zuerst nur Kern-Anweisung, Index, Landkarte und
   persönliche Anweisung. Alles andere holt er, wenn die Aufgabe es braucht.
4. **Rahmen statt Weg.** Heutige Modelle arbeiten besser, wenn sie Ziel, Prüfkriterien, Wissen und Tools kennen, als wenn
   man ihnen jeden Schritt vorschreibt.
5. **Keine Quelle, keine Aussage.** Jede Aussage in der Wissensbasis hat eine Quelle. Was fehlt, wird als Lücke markiert, nicht erfunden.
6. **Nach außen nur Entwürfe.** Der Agent bereitet vor, der Mensch entscheidet und sendet. Rot bleibt rot, auch nach „ok“.
7. **Erst im Chat, dann automatisch.** Eine Automatisierung wiederholt auch jeden Fehler. Was von selbst laufen soll, muss
   vorher im Chat zuverlässig funktionieren.
8. **Besser werden die Dateien, nicht das Modell.** Korrekturen landen als Änderung in der Wissensbasis oder in einem Skill, nach
   Freigabe durch den Besitzer. Nichts ändert sich still.

## Was du brauchst
Das System ist an kein bestimmtes KI-Tool gebunden. Dein Setup muss aber diese Dinge können:
1. **Einen Agenten**, der Aufgaben in mehreren Schritten ausführt und über Connectors eure Tools nutzt.
2. **Ein aktuelles, leistungsfähiges Modell.** Welches, ist zweitrangig.
3. **Einen Ort für Wissensbasis und Skills**, an dem der Agent Dateien lesen kann. Ideal ist eine eingebaute Skill-Funktion.
4. **Anweisungen, die immer gelten:** eine für alle und eine je Person. Wo ein Tool sie nicht überall anwendet, steht in
   [../2-werkzeuge/](../2-werkzeuge/).
5. **Auslöser für Automatisierungen**, nach Zeitplan oder bei einem Ereignis.

Dazu kommen drei Dinge, die ihr selbst klären müsst: ein Tarif für Unternehmen mit Vertrag zur Auftragsverarbeitung, in
dem eure Daten nicht ins Training gehen; eine Person, die das System verantwortet; und für jeden Bereich jemanden, der
entscheidet, was dort gilt. Wo jede Vorlage in Claude, ChatGPT, Langdock oder Microsoft Copilot hinkommt, steht in
[../2-werkzeuge/](../2-werkzeuge/).

## Zwei Wege
- **Start-Weg:** alles im KI-Tool, ohne Programmieren. Wissensbasis und Skills liegen dort, wo das Tool Wissen und Anleitungen
  ablegt. Änderungen schlägt der Agent im Chat vor, der Besitzer übernimmt sie.
- **Ausbau-Weg:** alles als Dateien in einem Repository (einem versionierten Ordner, z. B. auf GitHub). Jede Änderung ist
  ein Änderungsvorschlag, den der Besitzer freigibt, und Prüfprogramme können Regeln mechanisch prüfen. Siehe
  [../2-werkzeuge/repository.md](../2-werkzeuge/repository.md).
Beide Wege nutzen dieselben Vorlagen aus [../4-vorlagen/README.md](../4-vorlagen/README.md).
