# KI-Betriebssystem

Alles, was du brauchst, um in deiner Firma ein KI-Betriebssystem aufzubauen: ein System, in dem eine KI so arbeitet wie
euer Team, mit dem Wissen der Firma, nach ihren Abläufen und Regeln, in ihren Tools. Unabhängig davon, ob ihr Claude,
ChatGPT, Langdock oder Microsoft Copilot nutzt.

**Für wen:** KI-Verantwortliche und alle, die KI in ihrer Firma einführen. Du musst nicht programmieren können. Alles hier
sind einfache Textdateien, die du im Browser lesen und für deine Firma anpassen kannst.

## So fängst du an
**Ihr nutzt Langdock?** Dann fang hier an: [Anleitung für Langdock](0-start-hier/langdock.md). Schritt für Schritt, ohne
Technik-Kenntnisse. Anleitungen für Claude, ChatGPT und Microsoft Copilot folgen.

Alle anderen Wege im Überblick. Sie lassen sich kombinieren.

1. **Verstehen:** Lies das [Konzept](1-konzept/README.md). Sieben Bausteine, acht Prinzipien, je Baustein ein kurzes Kapitel.
   In etwa 30 Minuten weißt du, wie das System funktioniert.
2. **Einrichten lassen:** Gib deinem KI-Tool den Skill [betriebssystem-einrichten](3-skills/betriebssystem-einrichten/SKILL.md)
   und sag „Richte unser KI-Betriebssystem ein“. Er stellt fest, in welchem Tool er läuft und welche Integrationen es dort
   gibt (oder fragt dich danach), fragt dich Schritt für Schritt ab und schlägt Wissensbasis, Regeln und Lernschleife vor. Wie du einen Skill in dein Tool
   bekommst, steht in [2-werkzeuge/](2-werkzeuge/).
3. **Selbst anpassen:** Kopier den Ordner [4-vorlagen/](4-vorlagen/README.md) und ersetze die Platzhalter. Ein ausgefülltes
   Beispiel für eine erfundene Firma liegt in [5-beispiel/](5-beispiel/).

**Der ganze Weg in sieben Schritten**, vom Download bis das Team damit arbeitet: [VORGEHEN.md](VORGEHEN.md).

**Herunterladen:** oben auf dieser Seite „Code“ → „Download ZIP“. Oder, wenn du mit Git arbeitest: das Repository klonen.

## Was hier liegt
| Ordner | Inhalt |
| --- | --- |
| [0-start-hier/](0-start-hier/langdock.md) | Anleitung für Einsteiger und die fertige Datei zum Hochladen in Langdock |
| [1-konzept/](1-konzept/README.md) | das Konzept zum Lesen: Prinzipien, sieben Bausteine, Begriffe |
| [2-werkzeuge/](2-werkzeuge/) | je KI-Tool: wo welche Vorlage hinkommt, was du abschalten musst, Datenschutz |
| [3-skills/](3-skills/README.md) | die fünf Skills, darunter Einrichten und Skills bauen, mit ihren Prüffällen |
| [4-vorlagen/](4-vorlagen/README.md) | die Vorlagen zum Kopieren und Ausfüllen |
| [5-beispiel/](5-beispiel/) | dieselben Vorlagen, ausgefüllt für die erfundene Musterwerk GmbH |

Der Ordner `.github/` enthält ein Prüfprogramm, das vor jeder Veröffentlichung nach sensiblen Daten sucht. Für deine
Einrichtung brauchst du ihn nicht.

## Die sieben Bausteine auf einen Blick
| Baustein | Was er ist |
| --- | --- |
| Agent | die KI, die Aufgaben in mehreren Schritten selbst erledigt, mit den Rechten der Person |
| Wissensbasis | das Firmenwissen als kurze Textdateien, eine je Thema, mit Quelle an jeder Aussage |
| Skills | schriftliche Anleitungen für wiederkehrende Aufgaben, mit prüfbaren Kriterien |
| Tools | die Systeme der Firma, verbunden über Connectors |
| Regeln | was der Agent selbst darf, was er vorher fragt und was er nie tut, dazu Sperren im Tool |
| Automatisierungen | Aufgaben, die von selbst laufen, nach Zeitplan oder Ereignis |
| Lernschleife | wie Korrekturen und neues Wissen ins System zurückfließen |

## Wichtig, bevor du echte Daten nutzt
- Nutzt einen **Firmentarif mit Vertrag zur Auftragsverarbeitung**, in dem eure Daten nicht ins Training gehen.
- **Nach außen gehen nur Entwürfe.** Schaltet im Tool alle Aktionen ab, die senden, löschen oder teilen
  ([Sperren-Checkliste](4-vorlagen/regeln/sperren-checkliste.md)).
- Holt **Datenschutz und Betriebsrat** dazu, bevor echte Daten hineinkommen.
- Dieses Repository ist **keine Rechtsberatung**. Die Angaben zu den Tools haben ein Datum und können veralten; prüft sie
  an der verlinkten Doku des Anbieters.

## Neue Stände
Wir entwickeln das Konzept weiter und veröffentlichen neue Stände hier. Was sich geändert hat, steht im
[CHANGELOG](CHANGELOG.md). Deine eigene Kopie pflegst du selbst; übernimm aus neuen Ständen, was für dich passt.

Lizenz: siehe [LICENSE](LICENSE).
