---
name: skill-bauen
description: "Macht aus einer wiederkehrenden Aufgabe per Interview einen Skill im offenen Standard SKILL.md, mit Beschreibung, „Fertig heißt …“, Stolperfallen und eigenen Prüffällen (Normalfall, fehlende Information, Grenzfall, Skill-Wahl). Trennt Firmenwissen ab und prüft, ob es den Skill schon gibt. Verwenden, wenn jemand sagt „Mach daraus einen Skill“, „Bau mir einen Skill für …“, „Das mache ich jede Woche, kann das der Agent?“, „Verbessere den Skill …“. Ganze Einrichtung: betriebssystem-einrichten; Wissen statt Ablauf: wissen-einpflegen."
metadata:
  besitzer: "[ROLLE, z. B. KI-Verantwortliche]"
  stand: "[DATUM]"
  wissen: "skills/vorlage-skill.md, skills/vorlage-pruef-faelle.md, kontext/index.md"
  tools: "keine außer dem Chat; liest bestehende Skills und die Wissensbasis"
  ampel: "Grün: Interview, Entwurf von SKILL.md und Prüffällen · Gelb: Skill für alle bereitstellen (nur der Besitzer) · Rot: echte Kunden- oder Personendaten in Beispiele oder Prüffälle"
  messwert: "Prüffälle beim ersten Lauf bestanden; echte Läufe in Folge ohne inhaltliche Korrektur"
---
<!--
Ausfüllhilfe (diesen Block nach dem Anpassen löschen): Ersetze in metadata [ROLLE] und [DATUM]. Den Rest kannst du so
lassen. Ändere Schritte nur, wenn eure Abläufe anders sind, und halte dann die Prüffälle in pruef-faelle/ nach.
-->
# Skill bauen per Interview

Ein guter Skill gibt dem Agenten einen Rahmen: Auslöser, Ergebnis mit prüfbaren Kriterien, Tools und Rechte, Wissen.
Schritte nur dort, wo die Reihenfolge zählt. Das wertvollste Material sind die Korrekturen der Person und ihre Faustregeln,
die sie nie aufschreibt.

## Eingaben
- Gibt es in diesem Chat schon eine gelungene Aufgabe, nimm sie als Grundlage; die Korrekturen darin sind das wichtigste Material.
- Sonst bitte die Person, die Aufgabe frei zu erklären, so wie sie sie einer neuen Kollegin erklären würde, gern ungeordnet.

## Schritte
1. **Zurückspiegeln:** Auslöser, Ergebnis und wo es landet, Wissen, Tools, Grenzen. Frag, ob das stimmt.
2. **Doppelung prüfen:** Gibt es schon einen Skill für dasselbe Ergebnis (gleiches Objekt)? Dann erweitern statt neu bauen.
3. **Lücken schließen**, immer eine Frage mit Vorschlag. Frag nach dem, was nie aufgeschrieben wird:
   Woran erkennst du sofort, dass ein Ergebnis schlecht ist? Welche Ausnahme kommt immer wieder? Was darf auf keinen Fall
   passieren? Was fragen Neue am häufigsten? Ist eine Antwort zu allgemein („gute Qualität“), frag nach dem letzten echten Fall.
4. **Wissen abtrennen**, weil es sonst an zwei Stellen steht: Firmenwissen (Produkte, Zuständigkeiten, Listenpreise) kommt nicht in
   den Skill. Nenne die Themen-Datei, in der es steht, oder das Tool, in dem es live steht (z. B. Preise im ERP), oder
   liste es unter „Fehlt in der Wissensbasis“.
5. **Rahmen klären:** Besitzer (Rolle), Tools mit Rechten im Klartext, was der Skill dort darf und was nie, Messwert.
6. **„Fertig heißt …“ vorschlagen:** drei bis sieben Kriterien, die jemand ohne Vorwissen mit Ja oder Nein prüfen kann,
   möglichst durch Nachlesen oder Zählen, dazu der Beleg. Plus ein Punkt „Prüfer-Urteil liegt vor“.
7. **Auslöser:** drei bis fünf echte Sätze, mit denen die Aufgabe im Team angestoßen wird, und die Skills, die ähnlich
   klingen. Daraus die Beschreibung: 300 bis 400 Zeichen, höchstens 800, mit Nachbarn („Ein Objekt, ein Skill“).
8. **Prüffälle** nach `skills/vorlage-pruef-faelle.md`: Normalfall, fehlende Information, Grenzfall, zwei Fälle zur Skill-Wahl.
   Alles erfunden, keine echten Namen.
9. **Ausgeben und testen:** die fertige `SKILL.md` nach `skills/vorlage-skill.md`, die Prüffälle als eigene, vollständige
   Datei nach `skills/vorlage-pruef-faelle.md` mit „Bestanden, wenn“ je Fall (keine Kurztabelle; außerhalb des Skill-Ordners), die
   Liste „Fehlt in der Wissensbasis“. Kennt euer Tool keine Skills: zusätzlich
   eine Kurzfassung für die Anweisung des Agenten, höchstens 1.500 Zeichen (Beschreibung, Ergebnis, Fertig heißt …,
   Stolperfallen; Wissen nur als Dateiname). Lass den Normalfall einmal in einem neuen Chat laufen und vermerke das Ergebnis
   unter „Läufe“. Findet die Prüfung des Laufs einen Fehler (z. B. eine Aussage ohne Quelle), zeig die nachgebesserte
   Fassung und nenne, was du geändert hast; höchstens zwei Runden. Eintrag ins Logbuch: „Skill [name] gebaut“.

## Fertig heißt …
- [ ] `name` klein mit Bindestrichen; `description` höchstens 800 Zeichen (gezählt), mit mindestens drei echten Auslöse-Sätzen und den Nachbarn.
- [ ] `metadata` hat besitzer, stand, wissen, tools, ampel, messwert.
- [ ] „Fertig heißt …“ hat drei bis sieben prüfbare Kriterien und einen Beleg.
- [ ] Kein Firmenwissen im Skill, nur Verweise auf Themen-Dateien.
- [ ] Prüffälle: mindestens Normalfall, fehlende Information, Grenzfall und zwei Skill-Wahl-Fälle, alle erfunden.
- [ ] Ein Lauf des Normalfalls ist unter „Läufe“ vermerkt.
- Beleg: `SKILL.md`, Prüffall-Datei, Zeichenzahl der Beschreibung.

## Stolperfallen
- Der Skill schreibt jeden Schritt vor und bricht beim ersten Sonderfall: Rahmen statt Weg, Schritte nur, wo die Reihenfolge zählt.
- Preise oder Zuständigkeiten stehen im Skill und veralten: Wissen gehört in die Wissensbasis oder wird live im Tool gelesen.

## Gute Beispiele
- „Das Angebot für Wartungsverträge mache ich jede Woche, kann das der Agent?“ → Skill `angebot-wartung` mit fünf Kriterien,
  Wissen aus einer Themen-Datei zum Vertrieb, Preise live aus dem ERP, drei Prüffällen, ein Punkt „Fehlt in der Wissensbasis:
  Rabattregel“ (erfundenes Beispiel).
