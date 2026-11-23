# Vorlage für einen neuen Skill

Kopier den Block unten in einen neuen Ordner `skills/<name>/SKILL.md` und ersetze die Platzhalter. Lass die
Anführungszeichen um die Beschreibung stehen: Ohne sie lehnen Tools die Datei ab, sobald die Beschreibung einen
Doppelpunkt enthält. Am leichtesten geht es
mit dem Skill [skill-bauen](skill-bauen/SKILL.md), der dich per Interview durchführt. Regeln für Skills:
[../1-konzept/03-skills.md](../1-konzept/03-skills.md).

```markdown
---
name: [aufgabe-in-kleinbuchstaben]
description: "[Was der Skill macht und was am Ende wo vorliegt, in einem Satz.] Verwenden, wenn jemand sagt „[echter Satz 1]“, „[echter Satz 2]“, „[echter Satz 3]“. [Aufgabe des Nachbarn]: [name-des-nachbarn]. Nicht für [klare Grenze]."
metadata:
  besitzer: "[ROLLE, die Änderungen freigibt]"
  stand: "[DATUM]"
  wissen: "[bereich/datei.md, bereich/datei.md]"
  tools: "[Tool: Rechte im Klartext, z. B. Postfach: lesen · CRM: Entwürfe anlegen]"
  ampel: "Grün: [macht der Agent] · Gelb: [fragt er vorher] · Rot: [nie]"
  messwert: "[woran ihr merkt, dass der Skill hilft, z. B. Minuten Nacharbeit je Ergebnis]"
---
# [Titel der Aufgabe]

[Zwei bis drei Sätze zur Lage: Wer bittet in welcher Situation, was braucht die Person am Ende, was macht ein Ergebnis gut.
Was die Eingaben nicht hergeben, erfindest du nicht, sondern markierst es als [OFFEN: …].]

Lies vor der Arbeit die Dateien unter `wissen`. Was dort steht, gilt; [Firmenwissen] kommt nur von dort, weil [Grund].

## Ergebnis
- [Was am Ende wo liegt, z. B. „Entwurf im CRM am Kunden“]
- [Was die Person in deiner Antwort bekommt, z. B. „Link, zuerst alles Offene“]

## Eingaben
- [Was du brauchst und wo du es findest]
- Fehlt etwas: [eine Rückfrage mit Vorschlag | als [OFFEN: …] markieren und weiterarbeiten]

## Schritte (nur, wo die Reihenfolge zählt)
1. [Schritt, der vor allem anderen kommen muss], weil [Grund].
2. [Weiterer Schritt mit fester Reihenfolge], weil [Grund].
3. Prüfen lassen, bevor etwas in ein System geht: Skill `pruefer` mit [Ergebnis, Bitte, „Fertig heißt …“, Dateien].
   Höchstens zwei Runden nachbessern, danach die offenen Punkte oben in deine Antwort.
4. Ablegen am Ergebnisort, Eintrag ins Logbuch: „[Titel ohne Namen]“, Link.

## Fertig heißt …
- [ ] [Prüfbares Kriterium, z. B. „Jeder Preis steht so in …“]
- [ ] [Zählbares Kriterium, z. B. „höchstens 150 Wörter“]
- [ ] [Grenze, z. B. „nur Entwurf, nichts gesendet“]
- [ ] Prüfer-Urteil liegt vor; was offen ist, steht oben in der Antwort.
- Beleg: [was du vorlegst, z. B. Link, Prüfer-Urteil]

## Stolperfallen
- [Fehler, der wirklich passiert ist: was passiert ist und was du jetzt tust] ([Korrektur ROLLE, DATUM])

## Gute Beispiele
- [Bitte → Ergebnis in einer Zeile; höchstens drei; längere in references/]
```
