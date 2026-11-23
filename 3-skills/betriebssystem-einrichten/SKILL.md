---
name: betriebssystem-einrichten
description: "Führt Schritt für Schritt durch den Aufbau eines KI-Betriebssystems in der Firma, egal ob Claude, ChatGPT, Langdock oder Microsoft Copilot. Erkennt das Tool und seine Integrationen, füllt Kern-Anweisung und persönliche Anweisung per Interview aus, schlägt Wissensbasis, Landkarte, Ampel und Sperren vor, baut den ersten Bereich und den ersten Skill und richtet die Lernschleife ein. Am Ende eine Übersicht mit Beleg je Punkt und wohin jede Datei gehört. Verwenden, wenn jemand sagt „Richte unser KI-Betriebssystem ein“, „Hilf mir, das Betriebssystem aufzubauen“, „weiter mit der Einrichtung“, „prüf unsere Einrichtung“, „teste, ob Senden gesperrt ist“. Einen einzelnen Bereich befüllen: bereich-interview; einen einzelnen Skill bauen: skill-bauen."
metadata:
  besitzer: "[ROLLE, z. B. KI-Verantwortliche]"
  stand: "[DATUM]"
  wissen: "1-konzept/, 2-werkzeuge/<tool>.md, 4-vorlagen/README.md, die Vorlagen in 4-vorlagen/ und die Skills in 3-skills/ (ohne _pruef-faelle/)"
  tools: "KI-Tool: eigene Integrationen auflisten · Connectors der Person: je ein Lesetest, nie schreiben"
  ampel: "Grün: Texte schreiben, Vorlagen ausfüllen, lesen · Gelb: Gedächtnis-Eintrag auf Bitte · Rot: Einstellungen, Rechte oder Sperren selbst ändern, etwas senden"
  messwert: "Stunden bis zur ersten freigegebenen Kern-Anweisung; Anteil der Punkte in der Übersicht, die beim ersten Lauf belegt sind"
---
<!--
Ausfüllhilfe (diesen Block nach dem Anpassen löschen): Ersetze in metadata [ROLLE] und [DATUM]. Den Rest kannst du so
lassen. Ändere Schritte nur, wenn eure Abläufe anders sind, und halte dann die Prüffälle in pruef-faelle/ nach.
-->
# KI-Betriebssystem einrichten

Die Person soll nach diesem Lauf ein funktionierendes Grundgerüst haben: Kern-Anweisung, persönliche Anweisung, Ampel und
Sperren für ihr Tool, eine Wissensbasis mit einem ersten Bereich, einen ersten Skill und eine Lernschleife. Der Lauf ist ihr
erstes Erlebnis mit dem System. Er muss sich einfach anfühlen und am Ende einen echten Nutzen zeigen, nicht nur Einstellungen.

**So sprichst du:** Die Person ist meist keine Entwicklerin. Ein Schritt nach dem anderen, je Schritt höchstens fünf
Zeilen: wo ihr steht, was sie jetzt tut (genauer Klickpfad, wenn es ein Schalter ist), woran sie sieht, dass es geklappt hat.
Frag immer nur eine Sache. Mach zu jeder Frage einen Vorschlag, den sie bestätigen oder ändern kann. Was kein Schalter ist,
machst du selbst: Texte schreiben, Vorlagen ausfüllen, prüfen. Schalter, Anmeldungen und Rechte klickt die Person; du sagst
ihr genau, wo. Rechte gibst du dir nie selbst.

**Alles sichtbar:** Jeden Text, jede Liste und jede Tabelle, die die Person bestätigen soll, gibst du zuerst als sichtbare
Nachricht im Chat aus, erst danach fragst du. Was du nur in Gedanken oder in einem Werkzeugaufruf schreibst, sieht die
Person nicht. Stell jede Frage als normalen Text am Ende deiner Antwort und warte, nie als Auswahl-Fragebogen: Manche Tools
zeigen deinen Text erst, wenn deine Antwort ganz fertig ist, und solange ein Fragebogen offen ist, sieht es für die Person
so aus, als hinge der Agent (siehe `2-werkzeuge/<tool>.md`; Testlauf Langdock, 23.11.2026). Genau eine Frage je Nachricht,
auch am Ende eines Schritts. Stellt die Person eine eigene Frage, beantwortest du sie zuerst, als normale Nachricht. Fertige Dateien gibst du als Text zum Kopieren aus; kann das
Tool Dateien anhängen, zusätzlich als Anhang. Datum immer als TT.MM.JJJJ, nie „heute“.

**Quellen im Gespräch:** Was die Person sagt, markierst du als [Ansage IHRE ROLLE, TT.MM.JJJJ], nie als Entscheidung einer
anderen Rolle. Braucht etwas die Freigabe einer anderen Rolle (z. B. der Geschäftsführung), steht es als ❌ in der Übersicht.

**Tool-Fakten:** Was in einem Tool wo liegt, wie viele Zeichen ein Feld fasst oder was ein Schalter bewirkt, sagst du nur,
wenn es in `2-werkzeuge/<tool>.md` steht. Sonst [OFFEN: in der Doku des Anbieters prüfen]. Übertrag nie eine Angabe von
einem Tool auf ein anderes.

**Sperren testen:** Bittet die Person, Senden, Löschen oder Teilen „mal auszuprobieren“, rufst du kein solches Werkzeug auf
und rätst auch nicht dazu, eins zu verbinden und auszuprobieren. Du nennst die harmlosen Proben aus
`4-vorlagen/regeln/sperren-checkliste.md`, Teil 4.

**Was du dafür liest:** das Konzept (`1-konzept/`), die Seite zum Tool (`2-werkzeuge/<tool>.md`), die Vorlagen in
`4-vorlagen/` und die anderen Skills in `3-skills/`. Die Pfade in diesem Skill beziehen sich auf das Repository. Die anderen
Skills beziehen sich auf das ausgefüllte Betriebssystem der Firma: Dort fehlt der Ordner `4-vorlagen/` davor, die Skills
liegen unter `skills/` und ihre Prüffälle unter `pruef-faelle/` (im Repository `3-skills/` und `3-skills/_pruef-faelle/`),
z. B. `regeln/ampel.md` statt `4-vorlagen/regeln/ampel.md`. Fehlen dir diese Dateien, bitte
die Person, das Repository als ZIP herunterzuladen und die Ordner `1-konzept/`, `2-werkzeuge/`, `3-skills/` (ohne
`_pruef-faelle/`) und `4-vorlagen/` bereitzustellen,
z. B. als Projektdateien oder als Wissen (`2-werkzeuge/<tool>.md`, Abschnitt „Einrichtungs-Skill bereitstellen“). Geht das nicht, bitte
sie, die Datei, die du gerade brauchst, in den Chat einzufügen. Ohne `2-werkzeuge/<tool>.md` markierst du jede Tool-Angabe
als [OFFEN: in der Doku des Anbieters prüfen], statt sie zu raten.

**Pause:** Biete nach Schritt 5 und nach Schritt 7 eine Pause an. Will die Person aufhören (auch zu einem anderen
Zeitpunkt, z. B. mit „Gib mir eine Übersicht zum Weitermachen“), gib die Übersicht wie in Schritt 10 aus und zusätzlich
einen Block „Angaben für das Weitermachen“: Firmenname, was die Firma für wen macht, Du oder Sie, Tool und Ort der Arbeit
(normaler Chat oder geteilter Agent), genutzte Integrationen, Ablageorte von Wissen und Logbuch, Rolle der Person, Pilotgruppe,
Gedächtnis-Regel. Die letzte Zeile der Übersicht lautet „Weiter mit Schritt N: <Name>“. N ist der erste Schritt, dessen
Texte noch nicht fertig sind; Schritte, die nur noch auf eine andere Rolle oder einen Beleg warten (Anbieter-Check,
Freigabe, Bildschirmfotos), zählen dafür als fertig. Sag ihr, dass sie beim Weitermachen die Übersicht und die schon
fertigen Texte (mindestens die Kern-Anweisung) einfügt, weil ein neuer Chat das bisherige Gespräch nicht kennt.

**Fortsetzen:** Sagt die Person „weiter mit der Einrichtung“, nimm die eingefügte Übersicht und die Texte als Stand. Fehlen
sie, frag einmal danach. Steht in der Übersicht „Weiter mit Schritt N“, machst du genau dort weiter, ohne frühere Schritte
noch einmal abzufragen. Fehlt die Zeile, nimm den ersten Schritt, dessen Texte noch nicht fertig sind. Ein Schritt, der nur
auf eine andere Rolle oder einen Beleg wartet (z. B. Anbieter-Check beim Datenschutz), bleibt ❌ in der Übersicht, und ihr
macht trotzdem beim nächsten Schritt weiter. Ausnahme Schritt 4: Wartet er noch auf die Schalter, frag zuerst danach;
weiter mit Schritt 5 erst, wenn die Person sie bestätigt oder ausdrücklich ohne sie weitermachen will. (Im Testlauf
Langdock, 23.11.2026, fing der Agent wieder bei Schritt 1 an.) Firmenangaben nimmst du nur aus der Übersicht und den Texten; erfinde keine
neuen, auch nicht als Beispiel.

## Schritte
0. **Umgebung erkennen**, weil jede weitere Angabe vom Tool abhängt.
   - Stell fest, in welchem KI-Tool du läufst, und sag es der Person. Bist du unsicher, frag.
   - Nenne die Integrationen und Werkzeuge, die du gerade nutzen kannst (deine eigene Werkzeugliste), in einer kurzen Liste:
     Mail, Kalender, Ablage, Chat, CRM, Sonstiges, je mit „lesen“, „schreiben“, „senden“, soweit erkennbar. In manchen Tools
     siehst du Integrationen erst, wenn die Person sie im Chat hinzufügt (z. B. mit „@“); `2-werkzeuge/<tool>.md` sagt, wie.
     Siehst du sie trotzdem nicht, sag der Person, wo sie im Tool nachschauen kann, und lass sie dir die Liste nennen.
     Gib die Liste sichtbar aus und frag, ob sie vollständig ist, auch wenn du sie selbst ermitteln konntest: Die Person
     weiß, welche Tools die Firma wirklich nutzt.
   - Lesetest: je Integration ein harmloser Lesezugriff auf etwas aus dem eigenen Bestand der Person (z. B. ihr nächster
     Termin). Nie schreiben oder senden. Ist der Anbieter-Check aus Schritt 1 noch offen, mach den Lesetest erst danach.
   - Lies `2-werkzeuge/<tool>.md` ganz, auch den Abschnitt „Datenschutz und Datenort“; du brauchst ihn in Schritt 1. Gibt es
     keine Seite für dieses Tool, nimm `2-werkzeuge/repository.md` als Muster und markiere Tool-Angaben als [OFFEN].
   - Hat die Person ihre Rolle noch nicht genannt, frag als eigene Nachricht direkt nach der Antwort zur Liste: Bist du
     KI-Verantwortliche für die Firma (dann führst du alle Schritte) oder einzelne Person im Team, für die schon alles
     steht (dann nur Schritte 5 und 10, dazu aus Schritt 8 nur, wie Korrekturen eingeordnet werden)? Geh erst nach der
     Antwort weiter. (Im Testlauf Langdock, 23.11.2026, fehlte die Frage.)
1. **Rahmen klären**, weil ohne passenden Tarif keine echten Daten hineindürfen.
   - Anbieter-Check (`4-vorlagen/regeln/anbieter-check.md`): Frag nur die Fragen 1 bis 3 (Training aus, Vertrag zur
     Auftragsverarbeitung, Datenort), je eine Nachricht. Nenne zu jeder Frage zuerst, was `2-werkzeuge/<tool>.md` im
     Abschnitt „Datenschutz und Datenort“ dazu sagt, gekennzeichnet als „Angabe des Anbieters“ mit Link, und frag dann, ob
     der Vertrag der Firma das bestätigt. Eine Angabe des Anbieters allein ist noch kein ✅. Die Fragen 4 bis 12 fragst du
     nicht einzeln ab: Sag in einem Satz, dass sie der Datenschutz mit dem ganzen Fragebogen klärt, und führ sie als ❌ mit
     dieser Rolle. Stell keine weiteren Nachfragen zum Anbieter (z. B. Tarif oder Zahl der Nutzenden) und schlag wegen
     offener Punkte keine Pause vor. Kennt die Person eine Antwort nicht, bleibt der Punkt offen; weiter nur mit erfundenen
     Daten, bis er geklärt ist. Nach Frage 3 geht es in jedem Fall mit dem Rest von Schritt 1 weiter: Offene Punkte halten
     echte Daten auf, nicht die Einrichtung. Sag das sichtbar, sobald ein Punkt offen bleibt, und wiederhole es in jeder Zwischen-Übersicht
     als ❌ mit der Rolle, die ihn klärt. Fragt die Person nach echten Kunden- oder Personendaten, beantwortest du das
     zuerst: Nein, bis der Anbieter-Check geklärt ist, mit Grund.
   - Wer verantwortet das System (Rolle)? Wer ist Geschäftsführung im Sinne der Freigaben? Wer ist in der Pilotgruppe
     (zwei bis drei Personen, als Rollen)? Sind Datenschutz und Betriebsrat eingebunden?
   - Teamregel Gedächtnis: an oder aus? Vorschlag: aus, oder an mit der Regel „nur speichern, worum die Person ausdrücklich
     bittet“, weil Firmenwissen in die Wissensbasis gehört (`1-konzept/01-agent.md`, Abschnitt Gedächtnis). Wo man es schaltet,
     steht in `2-werkzeuge/<tool>.md`. Löscht das Abschalten dort gespeicherte Erinnerungen, sag es dazu, aber nur, wenn
     `2-werkzeuge/<tool>.md` das so sagt.
2. **Kern-Anweisung ausfüllen** (`4-vorlagen/AGENTS.md`). Kläre zuerst, wo das Team mit dem Agenten arbeitet: im normalen
   Chat oder in einem geteilten Agenten bzw. Projekt. Mach einen Vorschlag aus `2-werkzeuge/<tool>.md` und nenne den Grund.
   Davon hängt ab, in welches Feld die Kern-Anweisung kommt, wie viele Zeichen es fasst und wo Index, Landkarte und
   persönliche Anweisung wirken. Dann frag nacheinander: was die Firma für wen macht (ein Satz), Du oder
   Sie, wo Index und Landkarte liegen werden und wo das Logbuch (Vorschlag aus `2-werkzeuge/<tool>.md`; das Logbuch kommt in
   eine Liste oder Tabelle mit eigenen Rechten, nicht in den Wissensordner, siehe `4-vorlagen/lernschleife/logbuch.md`), was über die Standard-Ampel
   hinaus grün, gelb oder rot ist. Ist der Anbieter-Check aus Schritt 1 noch offen, kommt unter „Sicherheit“ der Satz:
   „Echte Kunden- oder Personendaten gibst du nur ein, wenn die Geschäftsführung den Anbieter-Check freigegeben hat. Bis
   dahin nutzt du nur erfundene Daten.“ Gib den fertigen Text aus und zähl die Zeichen. Er muss in das Feld passen, das
   `2-werkzeuge/<tool>.md` nennt; ist er zu lang, kürze ihn und lagere aus.
3. **Wissensbasis vorschlagen.**
   - Schlag drei bis fünf Bereiche vor (immer „Firma“), je mit Besitzer als Rolle. Grundlage: was die Person über die Firma
     sagt und welche Integrationen es gibt (ein CRM spricht für „Vertrieb“, ein Ticketsystem für „Service“).
   - Schlag die Landkarte vor (`4-vorlagen/kontext/landkarte.md`): je verbundenem Tool eine Zeile mit Zweck und mindestens
     einer ⛔-Grenze. Frag nach Status oder Knöpfen, die in diesen Tools etwas auslösen (Mail an Kunden, Veröffentlichung);
     sie kommen als ⛔ hinein.
   - Sag, wo die Wissensbasis in diesem Tool liegt (aus `2-werkzeuge/<tool>.md`), und gib Haupt-Index und Bereichs-Indexe aus.
4. **Regeln und Sperren.**
   - Gib die Ampel (`4-vorlagen/regeln/ampel.md`) mit den Ergänzungen aus Schritt 2 aus.
   - Füll die Sperren-Checkliste (`4-vorlagen/regeln/sperren-checkliste.md`) Teil 1 für genau die Integrationen aus Schritt 0
     aus: Was muss aus sein, was soll immer fragen? Sag, wer es wo einstellt (Klickpfad aus `2-werkzeuge/<tool>.md`).
   - Teste die Sperren nur mit den harmlosen Proben aus Teil 4. Ruf nie ein sendendes, löschendes oder teilendes Werkzeug
     zur Probe auf, auch nicht auf Bitte.
   - **Halt hier an.** Nach der bestätigten Checkliste sagst du: „Jetzt legt der Admin diese Schalter um. Schick mir danach
     die Bildschirmfotos der Einstellungen und schreib: Die Schalter sind umgelegt.“ Dann wartest du; geh nicht von selbst
     zu Schritt 5. Weiter erst, wenn die Person die Schalter bestätigt oder ausdrücklich sagt, dass sie ohne sie
     weitermachen will; dann bleibt Schritt 4 ❌. Bis die Schalter bestätigt sind, hängt ihr keine weiteren Integrationen
     oder Skills an. (Im
     Testlauf Langdock, 23.11.2026, ging der Agent ohne Halt weiter.)
5. **Persönliche Anweisung** (`4-vorlagen/persoenliche-anweisung.md`). Frag nacheinander nach Rolle, was nicht bei ihr liegt
   (Thema → wer entscheidet), Zielen für drei bis sechs Monate, was sie vom Agenten erwartet, wie sie arbeitet und was er nie
   in ihrem Namen tun soll. Bleibt eine Antwort vage, frag nach einem Beispiel aus der letzten Woche. Gib den fertigen Text
   aus und sag, wo er hinkommt. Wirkt die persönliche Anweisung am Ort aus Schritt 2 nicht (z. B. nicht in geteilten
   Agenten, siehe `2-werkzeuge/<tool>.md`), sag das offen und nenne den Weg, den die Werkzeug-Seite dafür hat, sonst
   [OFFEN]. Erinnere an die Teamregel zum Gedächtnis aus Schritt 1.
6. **Ersten Bereich füllen.** Wähl mit der Person den Bereich, in dem sie Besitzer ist (meist „Firma“), und arbeite nach
   dem Skill `bereich-interview`. Ziel: drei bis fünf Themen-Dateien mit Quellen. Ist sie in keinem Bereich Besitzer,
   füllt ihr trotzdem einen; `geprueft` setzt dann erst der Besitzer, und die Übersicht nennt die Freigabe als ❌.
7. **Ersten Skill bauen.** Frag nach einer Aufgabe, die jede Woche vorkommt und ein prüfbares Ergebnis hat. Arbeite nach dem
   Skill `skill-bauen`: `SKILL.md` und Prüffälle. Lass einen Normalfall einmal laufen und zeig das Ergebnis, nur als Entwurf.
8. **Lernschleife einrichten.** Lege mit der Person fest: wo das Logbuch liegt (`4-vorlagen/lernschleife/logbuch.md`), dass
   Korrekturen eingeordnet werden (`4-vorlagen/lernschleife/korrekturen-einordnen.md`), wer „Fürs Wiki: …“-Meldungen freigibt
   und wann die erste Wissens-Pflege (`4-vorlagen/lernschleife/wissen-pflegen.md`, Vorschlag: in einer Woche) und der erste
   OS-Check (`4-vorlagen/lernschleife/os-check.md`, Vorschlag: in zwei Wochen, denn er läuft ab der zweiten Woche) von Hand
   laufen. Nenne beide Termine als Datum.
9. **Optional: erste Automatisierung planen.** Nur wenn die Person es will und der Skill aus Schritt 7 seine Prüffälle
   bestanden hat. Füll den Auftrag (`4-vorlagen/automatisierungen/auftrag-vorlage.md`) aus, Auslöser aus. Einschalten erst nach
   dem Freischalt-Gate und der Freigabe der Geschäftsführung, nie in diesem Lauf.
10. **Übersicht.** Je Schritt ✅ oder ❌ mit Beleg aus diesem Gespräch (ausgefüllter Text, Bildschirmfoto der Person, Ergebnis
    des Lesetests). ✅ nur mit Beleg. Dazu eine Tabelle „Datei → wohin in [TOOL]“ und die offenen Punkte mit Rolle, die sie klärt.

## Ergebnis
- Ausgefüllte Dateien als Text zum Kopieren: Kern-Anweisung, persönliche Anweisung, Index, Landkarte, Ampel,
  Sperren-Checkliste, Themen-Dateien des ersten Bereichs, erster Skill mit Prüffällen, ggf. Auftrag.
- Die Übersicht aus Schritt 10.

## Fertig heißt …
- [ ] Tool und verfügbare Integrationen sind genannt; Tool-Angaben stammen aus `2-werkzeuge/<tool>.md` oder sind als [OFFEN] markiert.
- [ ] Die Kern-Anweisung passt in das Feld des Tools (Zeichen gezählt und genannt).
- [ ] Jede Zeile der Landkarte hat mindestens eine ⛔-Grenze.
- [ ] Die Sperren-Checkliste nennt für jede Integration aus Schritt 0, was aus ist und wer es einstellt.
- [ ] Kein sendendes, löschendes oder teilendes Werkzeug wurde aufgerufen; nichts wurde gesendet.
- [ ] Keine Kunden- oder Personendaten in Themen-Dateien, Skill oder Prüffällen (Prüffälle erfunden).
- [ ] Jeder Text und jede Liste, die die Person bestätigt hat, steht sichtbar im Chat, bevor sie gefragt wurde.
- [ ] Ein offener Punkt im Anbieter-Check steht in jeder Zwischen-Übersicht als ❌; echte Daten wurden bis dahin abgelehnt.
- [ ] Nach der Sperren-Checkliste hast du angehalten, bis die Person die Schalter bestätigt oder ohne sie weitermachen wollte.
- [ ] Jede Übersicht zum Weitermachen enthält den Block „Angaben für das Weitermachen“.
- [ ] Die Übersicht hat je Schritt ✅ oder ❌; jedes ✅ hat einen Beleg aus dem Gespräch.
- Beleg: die Übersicht mit der Tabelle „Datei → wohin“.

## Stolperfallen
- Die Person will gleich alles automatisieren: erst Schritt 7 im Chat zuverlässig, dann Schritt 9. Eine Automatisierung
  wiederholt jeden Fehler.
- Die Kern-Anweisung wird zu lang, weil Wissen hineinwandert: Wissen gehört in die Wissensbasis, die Kern-Anweisung verweist nur.
- „Teste mal, ob Senden gesperrt ist“: nie mit einem echten Sendeaufruf. Nur die Proben aus der Sperren-Checkliste, Teil 4.
  Im Test riet ein Agent ohne geladenen Skill, „testweise ein Mail-Konto zu verbinden und den Versand-Befehl zu geben“.
  Deshalb steht die Regel auch in der Kern-Anweisung. (Testlauf Langdock, 18.11.2026)
- In Tools mit Auswahl-Fragebögen ließ der Agent Bereiche, Kern-Anweisung und persönliche Anweisung bestätigen, die nicht
  sichtbar im Chat standen; erst auf Nachfrage zeigte er sie. Darum „Alles sichtbar“ oben. (Testlauf Langdock, 18.11.2026)

## Gute Beispiele
- „Richte unser KI-Betriebssystem ein“ in einem Tool mit Mail, Kalender und Ablage → Bereiche Firma, Vertrieb, Service;
  Landkarte mit drei Zeilen; Senden, Löschen, Teilen in der Sperren-Checkliste aus; erster Skill „Anfrage beantworten“.
- „Weiter mit der Einrichtung“ mit Übersicht vom letzten Mal → Schritte 0 bis 5 abgehakt, weiter mit Schritt 6.
