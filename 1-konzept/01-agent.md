# 1. Agent: wer die Arbeit macht

## Was ist der Agent?
Die KI, die die Arbeit macht. „Agent“ heißt: Sie beantwortet nicht nur Fragen, sondern erledigt eine Aufgabe in mehreren
Schritten selbst, liest dafür Dateien und arbeitet in euren Tools. Der Agent ist austauschbar. Was ihn gut macht, liegt in
Textdateien außerhalb von ihm: Wissensbasis, Skills und Regeln.

## Ein Agent statt vieler
Viele Firmen bauen für jede Aufgabe einen eigenen Agenten oder GPT. Jeder hat seine eigene lange Anleitung, und in jeder
steht ein Teil des Firmenwissens, ein Teil der Regeln und ein Ablauf. Das Wissen ist dann zehnmal da und zehnmal
unterschiedlich. Zerlegt man diese Anleitungen, bestehen sie immer aus vier Teilen:
- Abläufe werden **Skills**,
- Wissen kommt in die **Wissensbasis**,
- Grenzen werden **Regeln**,
- Systeme werden **Tools**.
So entsteht ein Agent mit vielen Skills. Für bestehende Agenten gibt es unten einen Prompt, der sie zerlegt.

## Er sieht nur, was die Person sieht
Der Agent hat keinen eigenen Zugang zu euren Tools. Jede Person meldet sich mit ihrem eigenen Konto an (über Connectors),
und der Agent arbeitet mit diesem Konto. Ist ein Ordner für die Person nicht freigegeben, findet auch ihr Agent ihn nicht.
Rechte vergibt nur das Tool selbst. Fehlt dem Agenten ein Zugriff, sagt er es und sucht keinen Umweg.

## Was er zuerst liest
Zu Beginn jeder Aufgabe weiß der Agent nur, was er liest. Deshalb liest er immer zuerst vier Dinge:
1. die **Kern-Anweisung** ([../4-vorlagen/AGENTS.md](../4-vorlagen/AGENTS.md)): Wer wir sind, wo was liegt, Ampel, Grundregeln,
2. den **Index** der Wissensbasis: das Inhaltsverzeichnis des Firmenwissens,
3. die **Landkarte**: wo Daten außerhalb liegen und was er dort nie tut,
4. die **persönliche Anweisung** der Person ([../4-vorlagen/persoenliche-anweisung.md](../4-vorlagen/persoenliche-anweisung.md)).
Nicht jedes Tool wendet jede dieser Anweisungen überall an: Manche ersetzen in geteilten Agenten oder Projekten die
Anweisung für alle oder die persönliche Anweisung durch die des Agenten. Was in deinem Tool wo wirkt, steht in
[../2-werkzeuge/](../2-werkzeuge/); im Zweifel kommt das Wichtigste in die Anweisung des geteilten Agenten.
Alles andere lädt er erst, wenn die Aufgabe es braucht. Je weniger er am Anfang liest, desto besser bleibt er bei der
Aufgabe. Die Kern-Anweisung verweist deshalb auf Wissen, statt es zu enthalten. Richtwert: Kern-Anweisung, Ampel, Index
und Landkarte zusammen unter etwa 6.000 Zeichen.

## So läuft eine Aufgabe ab
1. Der Agent wählt anhand der Beschreibungen den passenden Skill.
2. Er lädt die Dateien der Wissensbasis, die der Skill nennt.
3. Er prüft die Regeln: Ampel und Grenzen der Landkarte.
4. Er arbeitet mit den Tools, nur mit den Rechten der Person.
5. Ein zweiter, unabhängiger Agent prüft das Ergebnis gegen die Kriterien des Skills.
6. Der Mensch gibt frei oder korrigiert. Ins Logbuch kommt ein kurzer Eintrag.

## Gedächtnis
Viele Tools haben ein Gedächtnis, das sich Dinge aus Chats merkt. Für ein Betriebssystem ist das eine Teamregel:
Firmenwissen gehört in die Wissensbasis, wo alle es sehen und der Besitzer es prüft, nicht in das Gedächtnis einer Person.
Legt fest, ob das Gedächtnis an oder aus ist. Ist es an, speichert der Agent nur, worum die Person ausdrücklich bittet.

## Rollen
| Rolle | Aufgabe |
| --- | --- |
| Geschäftsführung | gibt Regeln, Sperren, neue Rechte und Automatisierungen frei |
| KI-Verantwortliche | baut und betreut das System, richtet Personen ein |
| Besitzer je Bereich | entscheidet, was in seinem Bereich gilt, gibt Wissen und Skills frei |
| Alle | arbeiten mit dem Agenten, melden neues Wissen mit „Fürs Wiki: …“ |
Startet mit einer Pilotgruppe von zwei bis drei Personen. Holt Datenschutz und, wo es einen gibt, den Betriebsrat dazu,
bevor echte Daten hineinkommen.

## Vorlagen
- Kern-Anweisung: [../4-vorlagen/AGENTS.md](../4-vorlagen/AGENTS.md)
- Persönliche Anweisung: [../4-vorlagen/persoenliche-anweisung.md](../4-vorlagen/persoenliche-anweisung.md)
- Einrichtung je Person: Skill [betriebssystem-einrichten](../3-skills/betriebssystem-einrichten/SKILL.md)
- Wo das in deinem Tool hinkommt: [../2-werkzeuge/](../2-werkzeuge/)

### Prompt: bestehende Agenten und GPTs zerlegen
```
Hier sind die Anleitungen unserer bestehenden Agenten bzw. GPTs, je mit Namen:
[ANLEITUNGEN]
Und hier unsere Kern-Anweisung: [KERN-ANWEISUNG | noch keine]

Sortier jeden Satz der Anleitungen in eine Spalte:
- Kern-Anweisung: gilt für alle Aufgaben, nur was in unserer Kern-Anweisung noch fehlt
- Wissensbasis: Wissen über uns (mit Thema)
- Skill: Schritte einer bestimmten Aufgabe (mit Aufgabe)
- persönlich: gilt nur für eine Person (mit Rolle)
- Grenze: was der Agent in einem Tool nie tut (mit Tool)
- Automatisierung: soll ohne Bitte laufen (mit Auslöser); was dabei senden oder posten würde, zusätzlich als Grenze
- nicht ins System: Kunden- und Personendaten, Vertrauliches (nur sagen, wo es hingehört)
- streichen: veraltet, doppelt, Allgemeinwissen oder Rollensätze („Du bist …“)
Markiere doppelte Sätze und Widersprüche zwischen den Anleitungen.
Ändere keinen Wortlaut. Enthält ein Satz zwei Dinge, setz ihn in jede passende Spalte und markier ihn mit „geteilt“.
Gib am Ende aus: eine Themenliste für die Wissensbasis, mögliche Skills mit je einem Satz Beschreibung und die Widersprüche
als Fragen an [ROLLE].
```

Weiter: [2. Wissensbasis](02-wissensbasis.md)
