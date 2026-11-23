# Vorgehen: vom Download bis das Team damit arbeitet

Sieben Schritte, in dieser Reihenfolge. Jeder Schritt sagt, wer ihn macht, wo die Details stehen und woran du merkst, dass
er fertig ist. Was in deinem Tool wo liegt, steht auf der Seite zu deinem Tool in [2-werkzeuge/](2-werkzeuge/): Claude,
ChatGPT, Langdock, Microsoft Copilot oder der Weg mit einem Repository. Diese Seite nennen wir unten kurz „deine
Werkzeug-Seite“.

**Wer ist wer:** „Du“ bist die Person, die das System verantwortet. „Admin“ ist, wer das KI-Tool verwaltet (bei Claude der
Owner). Die Geschäftsführung gibt Regeln frei, die Besitzer der Bereiche das Wissen und die Skills ihres Bereichs.

## 1. Vorab klären
**Wer:** du, mit Geschäftsführung und Datenschutz.
- Firmentarif mit Vertrag zur Auftragsverarbeitung, in dem eure Daten nicht ins Training gehen (deine Werkzeug-Seite, ganz
  oben „Tarif“ bzw. „Lizenz“ und Abschnitt „Datenschutz und Datenort“).
- Anbieter-Check ausfüllen: [4-vorlagen/regeln/anbieter-check.md](4-vorlagen/regeln/anbieter-check.md).
- Datenschutz und Betriebsrat einbinden, bevor echte Daten ins Tool kommen.
- Beim Weg mit einem Repository gelten Tarif und Datenschutz des Agenten, mit dem du arbeitest, und des Dienstes, auf dem
  das Repository liegt (z. B. GitHub). Prüf beide in deren Doku.

**Fertig, wenn:** der Anbieter-Check ein Ergebnis hat (freigegeben oder freigegeben mit Auflagen) und eure
Datenschutz-Fachleute es bestätigt haben. Bis dahin arbeitest du in allen weiteren Schritten nur mit erfundenen Daten.

## 2. Einrichtungs-Skill bereitstellen
**Wer:** du, bei manchen Tools mit dem Admin.
- Wie der Skill in dein Tool kommt, steht auf deiner Werkzeug-Seite im Abschnitt „Einrichtungs-Skill bereitstellen“.
  Beim Weg mit einem Repository liegen Skill und Vorlagen schon im heruntergeladenen Ordner. Erwartet dein Agent Skills in
  einem eigenen Ordner, verweise von dort auf `3-skills/betriebssystem-einrichten/`
  ([2-werkzeuge/repository.md](2-werkzeuge/repository.md), Zeile „Skills“).
- Die Prüffälle (`3-skills/_pruef-faelle/`) lädst du nicht mit hoch, sonst liest der Agent die erwarteten Antworten mit.
- Wo dein Tool es kann, stellst du den Skill zuerst nur für dich bereit. Gilt in deinem Tool alles, was du hochlädst,
  sofort für alle (z. B. Skills, die der Owner in Claude bereitstellt), sag das dem Team vorher.

**Fertig, wenn:** der Agent auf „Richte unser KI-Betriebssystem ein“ dein Tool nennt, die Integrationen auflistet, die er
sieht, und fragt, ob die Liste vollständig ist (Schritt 0 des Skills).

## 3. Einrichtung im Chat durchlaufen
**Wer:** du; in Schritt 4 der Einrichtung zusätzlich der Admin.
- Sag „Richte unser KI-Betriebssystem ein“. Der Skill
  [betriebssystem-einrichten](3-skills/betriebssystem-einrichten/SKILL.md) fragt dich in elf Schritten ab (0 bis
  10): Tool und Integrationen, Rahmen, Kern-Anweisung, Wissensbasis, Regeln und Sperren, persönliche Anweisung, erster
  Bereich, erster Skill, Lernschleife, optional eine Automatisierung als Plan (nur wenn der erste Skill seine Prüffälle
  bestanden hat), Übersicht.
- Er gibt jeden Text fertig zum Kopieren aus. Nach Schritt 5 und 7 bietet er eine Pause an; mit „weiter mit der
  Einrichtung“ und der letzten Übersicht geht es später weiter.
- **Bei Schritt 4 der Einrichtung hältst du an:** Der Admin setzt jetzt die Sperren (Schritt 4 dieser Seite), bevor die
  Einrichtung weitergeht. Bis dahin nutzt der Agent Integrationen nur lesend.
- Plan ein bis zwei Stunden ein (so im Test mit Langdock). Für deine Antworten musst du die Firma kennen, nicht die Technik.

**Fertig, wenn:** die Übersicht aus Schritt 10 vorliegt: je Schritt ✅ mit Beleg oder ❌ mit der Rolle, die es klärt, und
die Tabelle „Datei → wohin“.

## 4. Sperren setzen (während Schritt 4 der Einrichtung)
**Wer:** der Admin.
- Bevor die Einrichtung über ihren Schritt 4 hinausgeht und bevor ihr weitere Integrationen oder Skills anhängt: alles
  abschalten, was sendet, löscht, teilt, einlädt, veröffentlicht oder bezahlt. Wo genau, steht auf deiner Werkzeug-Seite im
  Abschnitt „Was du abschalten musst“.
- Grundlage ist die Sperren-Checkliste, die der Skill in seinem Schritt 4 ausfüllt
  ([4-vorlagen/regeln/sperren-checkliste.md](4-vorlagen/regeln/sperren-checkliste.md), Teile 1 bis 3).
- Testen nur mit den harmlosen Proben aus Teil 4 der Checkliste. Nie mit echtem Senden, Löschen oder Teilen.

**Fertig, wenn:** je Integration ein Bildschirmfoto der Einstellungen vorliegt und die Proben aus Teil 4 bestanden sind.

## 5. Freigabe holen
**Wer:** die Geschäftsführung, du legst vor.
- Die Geschäftsführung gibt Kern-Anweisung, Ampel, die Grenzen in der Landkarte, die Sperren-Checkliste und die
  Freigabe-Regeln selbst frei ([4-vorlagen/regeln/freigabe-regeln.md](4-vorlagen/regeln/freigabe-regeln.md)).
- Alle Bereiche starten in Stufe 1: Der Agent schlägt Änderungen vor, der Besitzer übernimmt sie.
- Die Dateien des ersten Bereichs gibt dessen Besitzer frei; erst dann trägt er das Prüfdatum `geprueft` ein.

**Fertig, wenn:** die Freigabe der Geschäftsführung schriftlich vorliegt.

## 6. Einbauen und Pilot starten
**Wer:** du; die Kern-Anweisung trägt ein, wer das Tool verwaltet oder den Agenten bearbeiten darf.
Lege die Texte aus der Einrichtung dort ab, wo die Tabelle „Datei → wohin“ und deine Werkzeug-Seite im Abschnitt „Wo
kommt was hin?“ es sagen. Diese Reihenfolge:
1. Kern-Anweisung ([4-vorlagen/AGENTS.md](4-vorlagen/AGENTS.md)), dazu Haupt-Index und Landkarte, wo dein Tool sie in der
   Anweisung braucht.
2. Wissensbasis: Index, Landkarte und die Dateien des ersten Bereichs ([4-vorlagen/kontext/](4-vorlagen/kontext/)).
3. Skills, darunter den Prüfer. Eine Integration hängst du nur an, wenn ihre Sperren aus Schritt 4 stehen.
4. Prüffälle und Mess-Fälle an einen Ort, den der Agent nicht als Wissen hat.
5. Logbuch als Liste mit eigenen Rechten, nicht im Wissensordner. Der Agent darf dort nur anlegen, Ändern und Löschen sind
   gesperrt. Wie das in deinem Tool geht und ob es überhaupt geht, steht auf deiner Werkzeug-Seite in der Zeile „Logbuch“.
6. Nimm die Dateien für die Einrichtung (`1-konzept/`, die Werkzeug-Seite, die leeren Vorlagen aus `4-vorlagen/` und die
   Skill-Dateien aus `3-skills/`) aus dem Wissen, sobald die ausgefüllten Fassungen liegen. Sonst findet der Agent die leere Vorlage statt der echten Datei.

Dann den Pilot starten:
- Prüf in einem neuen Chat eine der Testfragen aus dem ersten Bereich (die liefert das Bereichs-Interview): Der Agent muss
  die richtige Datei als Quelle nennen.
- Miss einmal den Ausgangswert: Du lässt 10 bis 20 Mess-Fälle in einem neuen Chat ohne Gedächtnis laufen
  ([4-vorlagen/lernschleife/mess-faelle.md](4-vorlagen/lernschleife/mess-faelle.md)).
- Gib den Agenten und die Skills zuerst nur der Pilotgruppe (zwei bis drei Personen). Wirkt ein Ort in deinem Tool sofort
  für alle (z. B. die Anweisung für alle in Claude), sag es dem ganzen Team vorher.
- Jede Person der Pilotgruppe richtet ihre persönliche Anweisung ein. Dafür reicht der Einrichtungs-Skill in der Rolle
  „einzelne Person im Team“ (Schritte 5 und 10, dazu aus Schritt 8, wie Korrekturen eingeordnet werden). Wirkt die
  persönliche Anweisung in eurem geteilten Agenten oder Projekt nicht, steht auf deiner Werkzeug-Seite in der Zeile
  „Persönliche Anweisung“, was stattdessen gilt.

**Fertig, wenn:** der Agent die Testfrage mit der richtigen Quelle beantwortet, der Ausgangswert notiert ist und die
Pilotgruppe mit echter Arbeit startet.

## 7. Laufen lassen und verbessern
**Wer:** alle im Pilot. Die Besitzer der Bereiche geben Wissen und Skills frei, die Geschäftsführung Regeln und neue
Automatisierungen. Wissens-Pflege und OS-Check startest du.
- **Korrekturen:** Korrigiert jemand ein Ergebnis, ordnet der Agent jede Änderung ein: einmalig, Wissen oder Regel
  ([4-vorlagen/lernschleife/korrekturen-einordnen.md](4-vorlagen/lernschleife/korrekturen-einordnen.md)).
- **Neues Wissen:** „Fürs Wiki: …“ oder „Pflege das ein: …“ mit dem Skill
  [wissen-einpflegen](3-skills/wissen-einpflegen/SKILL.md); weitere Bereiche mit
  [bereich-interview](3-skills/bereich-interview/SKILL.md), weitere Skills mit
  [skill-bauen](3-skills/skill-bauen/SKILL.md).
- **Jede Woche, erst von Hand:** die Wissens-Pflege (prüft, ob das Wissen stimmt und auffindbar ist,
  [4-vorlagen/lernschleife/wissen-pflegen.md](4-vorlagen/lernschleife/wissen-pflegen.md)) und ab der zweiten Woche der OS-Check
  (prüft, ob das System selbst noch funktioniert, [4-vorlagen/lernschleife/os-check.md](4-vorlagen/lernschleife/os-check.md)).
- **Automatisierungen erst, wenn eine Aufgabe im Chat zuverlässig läuft:** Auftrag
  ([4-vorlagen/automatisierungen/auftrag-vorlage.md](4-vorlagen/automatisierungen/auftrag-vorlage.md)), dann das Freischalt-Gate
  ([4-vorlagen/automatisierungen/freischalt-gate.md](4-vorlagen/automatisierungen/freischalt-gate.md)): Testlauf, Bewährung,
  Freigabe der Geschäftsführung. Jede Automatisierung steht mit einer Zeile in der Takt-Übersicht, auch eine
  ausgeschaltete ([4-vorlagen/automatisierungen/takt.md](4-vorlagen/automatisierungen/takt.md)).
- **Weitere Gruppen:** Anbieter-Check Frage 6 („Wer im Team bekommt das Tool?“) anpassen und von der Geschäftsführung
  freigeben lassen, dann den Agenten teilen und persönliche Anweisungen einrichten wie in Schritt 6.

**Fertig:** nie ganz. Das System wird besser, weil die Dateien besser werden, nicht das Modell.
