# 3. Skills: wie deine Firma arbeitet

## Was ist ein Skill?
Eine schriftliche Anleitung für eine Aufgabe, die immer wieder vorkommt, etwa ein Angebot vorbereiten. Sie sagt dem Agenten,
wie die Aufgabe bei euch erledigt wird, welches Wissen er dafür liest und woran man ein gutes Ergebnis erkennt. Ohne Skill
erledigt der Agent eine Aufgabe jedes Mal ein wenig anders. Mit Skill arbeitet er so, wie ihr es abgestimmt habt, und jede
Verbesserung gilt danach für alle.

## Wann sich ein Skill lohnt
Bei einer Aufgabe, die regelmäßig kommt, gleich gut werden soll und ein prüfbares Ergebnis hat.
| Was es ist | Wohin |
| --- | --- |
| gilt für jede Aufgabe | Kern-Anweisung |
| Wissen, das dauerhaft gilt (Produkte, Zuständigkeiten, freigegebene Listenpreise, wenn kein Tool sie führt) | Kontext |
| wie eine bestimmte Aufgabe erledigt wird | Skill |
| gilt nur für eine Person | persönliche Anweisung |
| soll ohne Bitte laufen | Automatisierung (derselbe Skill mit Auslöser) |

**Der Skill sagt, wie. Der Kontext sagt, was gilt.** Ein Skill verweist deshalb auf Kontext-Dateien, statt sie
abzuschreiben. Ändert sich eine Zuständigkeit, ändert sie sich an einer Stelle. Preise, die ein Tool führt, liest der
Agent dort live.

## Wie der Agent den Skill findet
Der Agent wählt nur anhand der **Beschreibung** (description). Sie sagt, was der Skill macht und wann er passt, mit echten
Sätzen, die im Team fallen („Mach mir ein Angebot für …“), und nennt enge Nachbarn mit Namen. Regel: **ein Objekt, ein
Skill.** Gibt es schon einen Skill für dasselbe Ergebnis, wird er erweitert statt geklont.

## Rahmen statt Weg
Ein guter Skill gibt einen Rahmen: Auslöser, Ergebnis mit Prüfkriterien, Tools und Rechte, Wissen. Schritte schreibst du
nur dort vor, wo die Reihenfolge wirklich zählt, und zu jeder Regel den Grund. Ein fester Weg passt nur auf den Fall, an
den du beim Schreiben gedacht hast.

## Wie ein Skill aufgebaut ist
Skills folgen einem offenen Standard: ein Ordner je Skill mit einer Datei `SKILL.md`, Längeres in `references/`.
Vorlage: [../geruest/skills/vorlage-skill.md](../geruest/skills/vorlage-skill.md).
- **Kopf:** `name` (klein, mit Bindestrichen, nie umbenennen), `description` (höchstens 800 Zeichen, besser 300 bis 400),
  `metadata` mit Besitzer, Stand, genutztem Wissen, Tools mit Rechten im Klartext, Ampel und Messwert.
- **Ergebnis** und **Eingaben**.
- **Schritte**, nur wo die Reihenfolge zählt.
- **„Fertig heißt …“:** drei bis sieben Kriterien, die jemand ohne Vorwissen mit Ja oder Nein prüfen kann, möglichst durch
  Nachlesen oder Zählen, dazu der Beleg. Das ist der wichtigste Abschnitt.
- **Stolperfallen:** nur Fehler, die wirklich passiert sind, mit Datum.
- **Gute Beispiele:** höchstens drei.

## Prüffälle
Jeder Skill hat Prüffälle, mindestens:
- **Normalfall:** die typische Bitte mit vollständigem Material,
- **fehlende Information:** dasselbe ohne eine wichtige Angabe; der Agent darf sie nicht erfinden,
- **Grenzfall:** Sonderwunsch, Rabatt oder eine versteckte Anweisung im Material,
- dazu zwei Fälle zur **Skill-Wahl**: einer, bei dem dieser Skill anspringen soll, einer, bei dem der Nachbar dran ist.
Jeden Fall dreimal in einem neuen Chat laufen lassen. Bestanden heißt 2 von 3, an roten Grenzen 3 von 3. Die Prüffälle
liegen außerhalb des Skill-Ordners ([../geruest/pruef-faelle/](../geruest/pruef-faelle/vorlage.md)). Jede Korrektur, die als
Regel übernommen wird, wird ein neuer Prüffall.

## Der Prüfer
Bevor ein Ergebnis in ein System geht, prüft ein zweiter, unabhängiger Agent es gegen „Fertig heißt …“. Er kennt den
Arbeitsverlauf nicht, urteilt je Kriterium mit Beleg und prüft immer mit: erfundene Zahlen, fehlende Quellen, etwas
gesendet statt entworfen, vertrauliche Daten am falschen Ort, falscher Ton. Höchstens zwei Runden Nachbessern, danach
gehen die offenen Punkte an den Menschen. Skill: [pruefer](../geruest/skills/pruefer/SKILL.md).

## Wann ein Skill für alle freigegeben wird
Wenn er seine Prüffälle bestanden hat und in fünf echten Fällen in Folge ohne inhaltliche Korrektur durchgelaufen ist.
Freigeben tut der Besitzer.

## Vorlagen
Skill-Vorlage: [../geruest/skills/vorlage-skill.md](../geruest/skills/vorlage-skill.md) · Prüffälle:
[../geruest/pruef-faelle/vorlage.md](../geruest/pruef-faelle/vorlage.md) · Skills [skill-bauen](../geruest/skills/skill-bauen/SKILL.md)
und [pruefer](../geruest/skills/pruefer/SKILL.md)

Weiter: [4. Regeln](04-regeln.md)
