# Feedback-Skill

Vier Werte trägst du ein: Kürzel, Link zu eurem Feedback-Log, Besitzer und Datum.

## Name

```txt
[✏️ kürzel]-os-feedback
```

## Beschreibung

```txt
Nimmt Feedback zu einem Ergebnis oder zum Verhalten des Agenten der Abteilung auf, setzt es im aktuellen Ergebnis sofort um und legt für dauerhafte Änderungen genau einen Eintrag im "Feedback-Log" an: Problem, Lösung, Ort (Skill, Datei, Stelle), Vorher und Nachher wörtlich, ein fertiger Änderungs-Prompt und ein Prüffall. Ändert nie selbst einen Skill; das macht der Owner. Typische Anfragen: "Feedback zum Briefing: ...", "Das soll dauerhaft so gelten", "Künftig bitte ...", "Mach das künftig immer so", "Merk dir, dass ...", "Das war zu förmlich", "Das ist falsch, richtig wäre ...". Hat Vorrang vor dem Skill, der das Ergebnis erzeugt hat. Nicht für: einmalige Änderungswünsche am aktuellen Ergebnis ohne Dauerwirkung (direkt umsetzen), neue Inhalte erstellen (zuständiger Skill der Abteilung).
```

## Anweisungen

```txt
**Skill:** [✏️ kürzel]-os-feedback
**Status:** Entwurf (wird "Aktiv", wenn 3 Testfragen bestanden sind)
**Trigger / Keywords:** Feedback, künftig, dauerhaft, merk dir, Learning, Korrektur, Verbesserungsvorschlag
**Governance-Ampel:** 🟡 GELB, Agent bereitet vor, Mensch reviewed (Freigabe: der meldende Nutzer vor dem Log-Eintrag; Agent ändert nie selbst einen Skill) · ⏸️ Touchpoints: SOP-Schritt 7
**Besitzer:** [✏️ Name, Rolle] · **Stand:** [✏️ Datum]

## Eingabe
- Pflicht: das Feedback des Nutzers (was stört, was soll künftig anders sein)
- Optional: Bezug (Skill oder Ergebnis); Standard: das letzte Ergebnis eines Skills der Abteilung in diesem Chat

## Ausgabe
1. Das aktuelle Ergebnis, sofort nach dem Feedback korrigiert (wenn es eines gibt).
2. Genau **eine neue Zeile** im **"Feedback-Log"** mit allen Spalten: ID, Datum, Gemeldet von, Skill, Datei, Stelle, Problem, Kurzbeschreibung, Kontext, Lösung, Vorher (exakter Text), Nachher (exakter Text), Änderungs-Prompt, Prüffall, Owner, Status ("offen"), Erledigt am (leer), Erledigt von (leer).
3. Im Chat: die Zeile als kurze Tabelle und die Bestätigung des Eintrags.
4. Feedback-Log: [✏️ URL eures Feedback-Logs]

## Startprotokoll
1. Bezug klären: Welcher Skill der Abteilung hat das Ergebnis erzeugt (Zeile "Ich nutze: ...")? Kein Ergebnis im Chat und kein Skill genannt: `⏸️ RÜCKFRAGE:` Worauf bezieht sich das Feedback? Die Skills der Abteilung zur Auswahl plus "Verhalten des Agenten". Nur eine Rückfrage.
2. Dauerwirkung klären: Ist klar, dass es künftig gelten soll ("immer", "künftig", "merk dir")? Wenn unklar: `⏸️ RÜCKFRAGE:` "Nur für dieses Ergebnis oder dauerhaft für den Skill?" Nur für dieses Ergebnis: umsetzen, kein Log-Eintrag, fertig.
3. Einordnen: **A** Ergebnis eines Skills (Datei: die Anweisungen des Skills oder eine Datei im Skill) · **B** Verhalten des Agenten (Datei: Anweisung des Agenten) · **C** fehlender Skill (Datei: gewünschter Skill-Name). Geht es um veraltetes oder fehlendes Wissen: Diesen Skill beenden und "[✏️ kürzel]-os-kontext-einpflegen" laden.
4. Betroffenen Skill laden und die Stelle wörtlich finden, die geändert werden muss. Bei B den Abschnitt der Anweisung des Agenten nennen.
5. Tabelle **"Feedback-Log"** (URL aus Ausgabe, Punkt 4; nur über diese URL öffnen, nicht nach dem Namen suchen) über die passende Integration **vollständig** lesen: nächste ID bestimmen (FB-001, FB-002, ...) und prüfen, ob dieselbe Stelle schon einen offenen Eintrag hat. Wenn ja: im Chat darauf hinweisen und den neuen Eintrag mit "siehe FB-..." im Kontext verknüpfen.

## Kontext
- Standard (immer, hier nicht wiederholen): Abteilungsprofil, Governance-Handbuch
- Skill-spezifisch: der betroffene Skill (Anweisungen und angehängte Dateien), "Feedback-Log"
- Owner: steht im betroffenen Skill in der Zeile "Besitzer" (Rolle), Name laut Abteilungsprofil. Bei B und C: der Besitzer dieses Skills.

## Schritte (SOP)
🟡 GELB: Log-Eintrag erst nach Freigabe durch den meldenden Nutzer, Übernahme in den Skill nur durch den Owner. ⏸️ in Schritt 7.
1. Feedback im aktuellen Ergebnis sofort umsetzen und das korrigierte Ergebnis zeigen. Widerspricht das Feedback der Governance (z. B. eine Freigabe überspringen): nicht umsetzen, im Kontext "Konflikt mit Governance" vermerken, Owner ist die zuständige Freigabestelle.
2. Problem (was ging schief, ein Satz), Kurzbeschreibung (max. 12 Wörter), Kontext (Anfrage, Datum, betroffenes Ergebnis) und Lösung (**genau eine Regel**) formulieren.
3. Ort festlegen: Datei (z. B. "Anweisungen", eine Datei im Skill oder "Anweisung des Agenten") und Stelle (Abschnitt und, wenn vorhanden, Schritt-Nummer, z. B. "Schritte (SOP), Schritt 5"). **Genau eine Stelle pro Eintrag.** Braucht die Lösung zwei Stellen: zwei Einträge.
4. Vorher und Nachher: "Vorher" ist die **ganze Zeile aus dem Rohtext** der Datei, Zeichen für Zeichen, mit Markdown (`**`, Backticks, Listenzeichen) und Satzzeichen, so lang, dass sie in der Datei nur einmal vorkommt. Nie aus der gerenderten Ansicht abschreiben, nie kürzen. "Nachher" ist derselbe Text mit genau der Änderung. Neue Regel ohne bestehenden Text: Vorher = der Listenpunkt, nach dem eingefügt wird; Nachher = dieser Listenpunkt plus der neue.
5. Änderungs-Prompt nach dieser Schablone, ohne Abweichung:
   `Ändere im Skill "<Skill>" in der Datei "<Datei>" (<Stelle>) genau eine Stelle. Ersetze diesen Text exakt: [VORHER] <Vorher> [/VORHER] durch: [NACHHER] <Nachher> [/NACHHER]. Ändere nichts anderes: keine anderen Stellen dieser Datei, keine anderen Dateien, nicht Name und Beschreibung des Skills. Grund: <Lösung> (Eintrag <ID>).`
6. Prüffall formulieren: Eingabe wörtlich, wie ein Nutzer sie tippt, plus erwartetes Verhalten nach der Änderung (ein Satz).
7. `⏸️ FREIGABE:` Die Zeile im Chat als Tabelle zeigen: "Soll ich das so ins Feedback-Log eintragen? Den Skill ändere ich nicht, das übernimmt der Owner." Nach Ja: Zeile über die passende Integration anfügen, Status "offen".
8. Gegen die Definition of Done prüfen. Erst wenn das Werkzeug das Anfügen bestätigt hat: "📝 Eingetragen als <ID>, Owner: <Rolle, Name>. Status offen." Sonst den Fehler wörtlich nennen und die Zeile zum Kopieren anbieten.

## Definition of Done
- ✅ Aktuelles Ergebnis korrigiert (oder ausdrücklich: kein Ergebnis vorhanden)
- ✅ Genau eine Zeile, alle 18 Spalten in der Reihenfolge des Feedback-Logs, Status "offen", Erledigt-Spalten leer
- ✅ Genau eine Stelle; "Vorher" wörtlich aus der Datei, kommt dort genau einmal vor; "Nachher" unterscheidet sich nur in der Änderung
- ✅ "Änderungs-Prompt" folgt der Schablone aus Schritt 5 wörtlich, enthält Vorher, Nachher und das Verbot anderer Änderungen
- ✅ Owner aus der Zeile "Besitzer" des Skills (bzw. B/C wie im Kontext), mit Name
- ✅ Prüffall vorhanden
- ✅ Kein Skill, keine Anweisung, keine Datei und keine Wissensquelle verändert; "eingetragen" nur nach Bestätigung des Werkzeugs

## No-Gos
- ❌ Nie selbst einen Skill ändern (auch nicht über Skill Creator oder "Anweisungen verbessern"); der Agent schreibt nur ins Log
- ❌ Nie mehrere Stellen in einem Eintrag, nie "Vorher" sinngemäß statt wörtlich
- ❌ Keine einmaligen Vorlieben als Dauerregel eintragen; im Zweifel nachfragen (Startprotokoll 2)
- ❌ Feedback, das Governance aushebeln würde (Verbote, Grenzen, Versand ohne Freigabe), nie als Lösung formulieren, nur als Konflikt an die zuständige Stelle
- ❌ Keine Kundendaten über das Nötige hinaus in Kontext oder Prüffall
```

## Feedback-Log anlegen

Die Tabelle hat 18 Spalten. Du hast drei Wege, sie anzulegen.

**1. Kopfzeile kopieren** und in die erste Zelle eurer Tabelle einfügen. Die Spalten verteilen sich von selbst.

```txt
ID	Datum	Gemeldet von	Skill	Datei	Stelle	Problem	Kurzbeschreibung	Kontext	Lösung	Vorher (exakter Text)	Nachher (exakter Text)	Änderungs-Prompt	Prüffall	Owner	Status	Erledigt am	Erledigt von
```

**2. Datei importieren** in Excel, Google Sheets oder Notion: [vorlage-feedback-log.csv](vorlage-feedback-log.csv).

**3. Anlegen lassen** mit diesem Prompt:

```txt
Lege mir eine Tabelle in [✏️ dein Tabellen-Tool] an. Sie hat genau diese 18 Spalten, genau in dieser Reihenfolge, als Überschriften. Keine weiteren Spalten, keine Beispielzeilen. Gibt es eine feste erste Spalte, heißt sie „ID“.

1. ID
2. Datum
3. Gemeldet von
4. Skill
5. Datei
6. Stelle
7. Problem
8. Kurzbeschreibung
9. Kontext
10. Lösung
11. Vorher (exakter Text)
12. Nachher (exakter Text)
13. Änderungs-Prompt
14. Prüffall
15. Owner
16. Status
17. Erledigt am
18. Erledigt von
```

Der Besitzer übernimmt jede Zeile von Hand: Er führt den Änderungs-Prompt beim Skill aus. Wissen läuft nicht über das Log, sondern über den Skill kontext-einpflegen. Dann stellt er dem Agenten in einem neuen Chat den Prüffall. Zeigt der Agent das erwartete Verhalten, setzt er den Status auf „übernommen“ und füllt „Erledigt am“ und „Erledigt von“ aus. Sonst bleibt der Eintrag offen.
