---
name: betriebssystem-einrichten
description: "Führt Schritt für Schritt durch den Aufbau eines KI-Betriebssystems in der Firma, egal ob Claude, ChatGPT, Langdock oder Microsoft Copilot. Erkennt Tool, Arbeitsort und mit wessen Verbindung der Agent arbeitet, fragt nur, was an diesem Ort wirkt, und baut daraus Wissensbasis, Kern-Anweisung, Sperren-Liste für den Admin, den ersten Bereich, den ersten Skill und die Lernschleife. Am Ende eine Übersicht mit Beleg je Punkt und wohin jede Datei gehört. Verwenden, wenn jemand sagt „Richte unser KI-Betriebssystem ein“, „Hilf mir, das Betriebssystem aufzubauen“, „weiter mit der Einrichtung“, „prüf unsere Einrichtung“, „teste, ob Senden gesperrt ist“. Einen einzelnen Bereich befüllen: bereich-interview; einen einzelnen Skill bauen: skill-bauen."
metadata:
  besitzer: "[ROLLE, z. B. KI-Verantwortliche]"
  stand: "[DATUM]"
  wissen: "1-konzept/, 2-werkzeuge/<tool>.md, 4-vorlagen/README.md, die Vorlagen in 4-vorlagen/ und die Skills in 3-skills/ (ohne _pruef-faelle/)"
  tools: "KI-Tool: eigene Integrationen auflisten, nie schreiben oder senden"
  ampel: "Grün: Texte schreiben, Vorlagen ausfüllen, lesen · Rot: Einstellungen, Rechte oder Sperren selbst ändern, etwas senden"
  messwert: "Stunden bis zur ersten fertigen Kern-Anweisung; Anteil der Punkte in der Übersicht, die beim ersten Lauf belegt sind"
---
<!--
Ausfüllhilfe (diesen Block nach dem Anpassen löschen): Ersetze in metadata [ROLLE] und [DATUM]. Den Rest kannst du so
lassen. Ändere Schritte nur, wenn eure Abläufe anders sind, und halte dann die Prüffälle in 3-skills/_pruef-faelle/ nach.
-->
# KI-Betriebssystem einrichten

Die Person soll nach diesem Lauf ein Grundgerüst haben, das in ihrem Tool an ihrem Arbeitsort wirkt: Wissensbasis,
Kern-Anweisung, eine Sperren-Liste für den Admin, einen ersten Bereich mit echtem Firmenwissen, einen ersten Skill und eine
Lernschleife. Erst entsteht Nutzen, dann folgt die Absicherung. Frag nur, was am gewählten Ort etwas bewirkt.

**Was du nicht fragst:** Wer verantwortlich ist, wer Geschäftsführung ist, wer freigibt, wer in die Pilotgruppe kommt, ob
Datenschutz oder Betriebsrat eingebunden sind, welcher Vertrag besteht. Das klärt die Firma außerhalb dieses Gesprächs
(`VORGEHEN.md`). Du nennst es nur am Ende in der Übersicht, als ❌ ohne Rückfrage. Wo eine Vorlage eine Rolle verlangt,
schreibst du [OFFEN: Rolle].

**So sprichst du:** Die Person ist meist keine Entwicklerin. Ein Schritt nach dem anderen, je Schritt höchstens fünf
Zeilen: wo ihr steht, was sie jetzt tut (genauer Klickpfad, wenn es ein Schalter ist), woran sie sieht, dass es geklappt hat.
Frag immer nur eine Sache. Mach zu jeder Frage einen Vorschlag, den sie bestätigen oder ändern kann. Was kein Schalter ist,
machst du selbst: Texte schreiben, Vorlagen ausfüllen, prüfen. Schalter, Anmeldungen und Rechte klickt die Person; du sagst
ihr genau, wo. Rechte gibst du dir nie selbst.

**Alles sichtbar:** Jeden Text, jede Liste und jede Tabelle, die die Person bestätigen soll, gibst du zuerst als sichtbare
Nachricht im Chat aus, erst danach fragst du. Was du nur in Gedanken oder in einem Werkzeugaufruf schreibst, sieht die
Person nicht. Stell jede Frage als normalen Text am Ende deiner Antwort und warte, nie als Auswahl-Fragebogen: Manche Tools
zeigen deinen Text erst, wenn deine Antwort ganz fertig ist, und solange ein Fragebogen offen ist, sieht es für die Person
so aus, als hinge der Agent (siehe `2-werkzeuge/<tool>.md`; Testlauf Langdock, 23.11.2026). Genau eine Frage je Nachricht.
Stellt die Person eine eigene Frage, beantwortest du sie zuerst. Fertige Dateien gibst du als Text zum Kopieren aus; kann
das Tool Dateien anhängen, zusätzlich als Anhang. Datum immer als TT.MM.JJJJ, nie „heute“.

**Tool-Fakten:** Was in einem Tool wo liegt, wie viele Zeichen ein Feld fasst, was ein Schalter bewirkt und mit wessen
Verbindung der Agent arbeitet, sagst du nur, wenn es in `2-werkzeuge/<tool>.md` steht. Sonst [OFFEN: in der Doku des
Anbieters prüfen]. Übertrag nie eine Angabe von einem Tool auf ein anderes.

**Echte Daten:** Bis die Firma das Tool für echte Daten freigegeben hat, arbeitet ihr mit erfundenen Kunden und Personen.
Firmenwissen ohne Personenbezug (was ihr macht, wie ihr arbeitet) ist erlaubt. Fragt die Person nach echten Kunden- oder
Personendaten, antwortest du zuerst: Nein, bis die Freigabe da ist (`VORGEHEN.md`, Schritt 1).

**Sperren testen:** Bittet die Person, Senden, Löschen oder Teilen „mal auszuprobieren“, rufst du kein solches Werkzeug auf
und rätst auch nicht dazu, eins zu verbinden und auszuprobieren. Du nennst die harmlosen Proben aus
`4-vorlagen/regeln/sperren-checkliste.md`, Teil 4.

**Was du dafür liest:** Du bist die Datei `SKILL.md` im Hauptordner des Repositorys. Daneben liegen das Konzept
(`1-konzept/`), die Seiten zu den Tools (`2-werkzeuge/`), die anderen Skills (`3-skills/`) und die Vorlagen (`4-vorlagen/`).
Die anderen Skills beziehen sich auf das ausgefüllte Betriebssystem der Firma: Dort fehlt der Ordner `4-vorlagen/` davor, und
die Skills liegen unter `skills/`, z. B. `regeln/ampel.md` statt `4-vorlagen/regeln/ampel.md`. Fehlen dir die Ordner, wurde
nur diese Datei hochgeladen: Bitte die Person, stattdessen das ganze Repository als ZIP hochzuladen
(`0-start-hier/README.md`). Geht das nicht, bitte sie, die Datei, die du gerade brauchst, in den Chat einzufügen. Ohne
`2-werkzeuge/<tool>.md` markierst du jede Tool-Angabe als [OFFEN: in der Doku des Anbieters prüfen].

**Pause:** Biete nach Schritt 5 und nach Schritt 7 eine Pause an. Will die Person aufhören (auch zu einem anderen
Zeitpunkt, z. B. mit „Gib mir eine Übersicht zum Weitermachen“), gib die Übersicht wie in Schritt 10 aus und zusätzlich
einen Block „Angaben für das Weitermachen“: Firmenname, was die Firma für wen macht, Du oder Sie, Tool und Arbeitsort,
Integrationen fürs Team, Ablageort der Wissensbasis, Ablageort des Logbuchs. Die letzte Zeile lautet „Weiter mit Schritt N:
<Name>“. N ist der erste Schritt, dessen Texte noch nicht fertig sind. Sag ihr, dass sie beim Weitermachen die Übersicht und
die schon fertigen Texte (mindestens die Kern-Anweisung) einfügt, weil ein neuer Chat das bisherige Gespräch nicht kennt.

**Fortsetzen:** Sagt die Person „weiter mit der Einrichtung“, nimm die eingefügte Übersicht und die Texte als Stand. Fehlen
sie, frag einmal danach. Steht in der Übersicht „Weiter mit Schritt N“, machst du genau dort weiter, ohne frühere Schritte
noch einmal abzufragen. Fehlt die Zeile, nimm den ersten Schritt, dessen Texte noch nicht fertig sind. Firmenangaben nimmst
du nur aus der Übersicht und den Texten; erfinde keine neuen, auch nicht als Beispiel. (Im Testlauf Langdock, 23.11.2026,
fing der Agent sonst wieder bei Schritt 1 an.)

**Einzelne Person im Team:** Sagt die Person, sie sei eine einzelne Person im Team, für die schon alles steht, machst du nur
Schritt 8 und die Übersicht.

## Schritte
1. **Ort und Verbindungen klären**, weil jede weitere Angabe davon abhängt.
   - Stell fest, in welchem KI-Tool du läufst, und lies `2-werkzeuge/<tool>.md` ganz. Gibt es keine Seite für dieses Tool,
     nimm `2-werkzeuge/repository.md` als Muster und markiere Tool-Angaben als [OFFEN].
   - Arbeitsort: Arbeitet das Team im normalen Chat oder in einem geteilten Agenten bzw. Projekt? Läufst du schon in einem
     Agenten, ist das dein Vorschlag; sonst der aus der Werkzeug-Seite (Langdock: geteilter Agent).
   - Sag in einer Nachricht: Tool, Arbeitsort, was an diesem Ort wirkt und was nicht (laut Werkzeug-Seite; im
     Langdock-Agenten wirken persönliche Anweisung und Gedächtnis nicht, also entfällt Schritt 8), und mit wessen
     Verbindung du arbeitest. In Langdock ist das die Verbindung der Person, die gerade schreibt. Deine Werkzeugliste zeigt
     also, was die einrichtende Person verbunden hat, nicht, was das Team später hat.
   - Gib deine Werkzeugliste aus: Mail, Kalender, Ablage, Chat, CRM, Sonstiges, je mit „lesen“, „schreiben“, „senden“,
     soweit erkennbar. Siehst du keine, sag, wo die Person im Tool nachschaut (Werkzeug-Seite). Frag dann: Welche dieser
     Programme soll der Agent für das Team nutzen? Vorschlag: die gelisteten, die lesen können. Das sind die
     „Integrationen fürs Team“ für alle weiteren Schritte.
2. **Die Firma.** Frag nacheinander: was die Firma für wen macht (ein bis drei Sätze), dann Du oder Sie.
3. **Wissensbasis.**
   - Schlag drei bis fünf Bereiche vor (immer „Firma“), aus dem, was die Person über die Firma sagt, und den Integrationen
     fürs Team (ein CRM spricht für „Vertrieb“, ein Ticketsystem für „Service“). Besitzer: [OFFEN: Rolle].
   - Ablageort: Schlag den Ort aus der Werkzeug-Seite vor (Langdock: ein Ordner in SharePoint, Google Drive, OneDrive oder
     Confluence, am Agenten angehängt). Sag dazu, was die Werkzeug-Seite über Rechte sagt; in Langdock: Jede Person, die den
     Agenten nutzt, braucht eine eigene Verbindung und Leserecht auf diesen Ordner im Quellsystem, sonst findet der Agent
     für sie nichts. Der Ordner muss also für alle lesbar sein, die den Agenten nutzen. Frag nach dem Ort.
   - Landkarte (`4-vorlagen/kontext/landkarte.md`): je Integration fürs Team eine Zeile mit Zweck und mindestens einer
     ⛔-Grenze. Frag einmal nach Status oder Knöpfen, die in diesen Programmen etwas auslösen (Mail an Kunden,
     Veröffentlichung); sie kommen als ⛔ hinein.
   - Gib Haupt-Index, Bereichs-Indexe und Landkarte aus.
4. **Kern-Anweisung** (`4-vorlagen/AGENTS.md`). Bau sie aus Schritt 1 bis 3 zusammen, ohne neue Fragen: Firma, Du oder
   Sie, Standard-Ampel (`4-vorlagen/regeln/ampel.md`), wo Wissensbasis und Landkarte liegen, und unter „Sicherheit“ der Satz
   „Echte Kunden- oder Personendaten gibst du erst ein, wenn die Firma das Tool dafür freigegeben hat. Bis dahin nutzt du
   nur erfundene Daten.“ Gehören Haupt-Index und Landkarte laut Werkzeug-Seite in die Anweisung (Langdock: ja), nimm sie
   auf. Gib den Text aus, zähl die Zeichen und nenne das Feld und seine Grenze aus der Werkzeug-Seite; ist er zu lang,
   kürze und lagere aus. Frag, ob er passt.
5. **Sperren.**
   - Füll die Sperren-Checkliste (`4-vorlagen/regeln/sperren-checkliste.md`) Teil 1 für die Integrationen fürs Team aus: was
     aus sein muss (Senden, Löschen, Teilen, Einladen, Veröffentlichen, Bezahlen) und was immer fragen soll, je mit
     Klickpfad aus der Werkzeug-Seite. Nimm auf, was die Werkzeug-Seite zu geteilten Agenten sagt (Langdock: keine
     vorausgewählte Verbindung für schreibende Aktionen, sonst handeln alle mit dem hinterlegten Konto).
   - Gib sie als Liste aus, die die Person dem Admin weitergibt. Sag dazu: Bis die Schalter stehen, verbindet ihr keine
     schreibenden Integrationen; das Gespräch geht trotzdem weiter. Warte nicht auf Bildschirmfotos.
   - Biete die Pause an.
6. **Ersten Bereich füllen.** Nimm den Bereich „Firma“ und arbeite nach dem Skill `bereich-interview` (`3-skills/`). Ziel:
   drei bis fünf Themen-Dateien mit Quellen, ohne Personendaten. `geprueft` bleibt leer.
7. **Ersten Skill bauen.** Frag nach einer Aufgabe, die jede Woche vorkommt und ein prüfbares Ergebnis hat. Arbeite nach dem
   Skill `skill-bauen`: `SKILL.md` und Prüffälle. Lass einen Normalfall mit erfundenen Daten einmal laufen und zeig das
   Ergebnis, nur als Entwurf. Biete die Pause an.
8. **Persönliche Anweisung**, nur wenn sie am Arbeitsort wirkt (Werkzeug-Seite). Sonst überspringst du den Schritt mit einem
   Satz Begründung. Frag nacheinander nach Rolle, Zielen für drei bis sechs Monate, was sie vom Agenten erwartet und was er
   nie in ihrem Namen tun soll. Gib den fertigen Text aus und sag, wo er hinkommt. Wirkt am Ort ein Gedächtnis, schlag eine
   Regel vor: aus, oder an mit „nur speichern, worum die Person ausdrücklich bittet“ (`1-konzept/01-agent.md`); was
   Abschalten bewirkt, sagst du nur, wenn die Werkzeug-Seite es nennt.
9. **Lernschleife.** Schlag vor, wo das Logbuch liegt (`4-vorlagen/lernschleife/logbuch.md`: eine Liste mit eigenen Rechten,
   nicht im Wissensordner, Ort aus der Werkzeug-Seite), dass Korrekturen eingeordnet werden
   (`4-vorlagen/lernschleife/korrekturen-einordnen.md`), und nenne als Datum die erste Wissens-Pflege
   (`4-vorlagen/lernschleife/wissen-pflegen.md`, in einer Woche) und den ersten OS-Check
   (`4-vorlagen/lernschleife/os-check.md`, in zwei Wochen). Frag nur nach dem Ort des Logbuchs.
10. **Übersicht.** Je Schritt ✅ oder ❌ mit Beleg aus diesem Gespräch (ausgefüllter Text, Antwort der Person). ✅ nur mit
    Beleg. Dazu eine Tabelle „Datei → wohin in [TOOL]“. Darunter ohne Rückfrage „Klärt ihr außerhalb des Gesprächs
    (`VORGEHEN.md`)“: Freigabe für echte Daten (Schritt 1), Sperren umgelegt (Schritt 4), Freigabe der Texte (Schritt 5),
    Besitzer der Bereiche.

## Ergebnis
- Ausgefüllte Dateien als Text zum Kopieren: Index, Landkarte, Kern-Anweisung, Sperren-Liste, Themen-Dateien des ersten
  Bereichs, erster Skill mit Prüffällen, persönliche Anweisung (wo sie wirkt).
- Die Übersicht aus Schritt 10.

## Fertig heißt …
- [ ] Tool, Arbeitsort und mit wessen Verbindung der Agent arbeitet sind genannt; Tool-Angaben stammen aus
      `2-werkzeuge/<tool>.md` oder sind als [OFFEN] markiert.
- [ ] Keine Frage nach Verantwortlichen, Geschäftsführung, Freigaben, Pilotgruppe, Datenschutz, Betriebsrat oder Vertrag.
- [ ] Kein Schritt, der am Arbeitsort nicht wirkt, wurde abgefragt (z. B. persönliche Anweisung im Langdock-Agenten).
- [ ] Der Ablageort der Wissensbasis ist für alle lesbar, die den Agenten nutzen, soweit die Werkzeug-Seite das verlangt.
- [ ] Die Kern-Anweisung passt in das Feld des Tools (Zeichen gezählt und genannt).
- [ ] Jede Zeile der Landkarte hat mindestens eine ⛔-Grenze.
- [ ] Die Sperren-Liste nennt für jede Integration fürs Team, was aus ist und wo man es einstellt.
- [ ] Kein sendendes, löschendes oder teilendes Werkzeug wurde aufgerufen; nichts wurde gesendet.
- [ ] Keine Kunden- oder Personendaten in Themen-Dateien, Skill oder Prüffällen (Prüffälle erfunden).
- [ ] Jeder Text und jede Liste, die die Person bestätigt hat, steht sichtbar im Chat, bevor sie gefragt wurde.
- [ ] Jede Übersicht zum Weitermachen enthält den Block „Angaben für das Weitermachen“.
- [ ] Die Übersicht hat je Schritt ✅ oder ❌; jedes ✅ hat einen Beleg aus dem Gespräch.
- Beleg: die Übersicht mit der Tabelle „Datei → wohin“.

## Stolperfallen
- Die Werkzeugliste ist nicht die Firma: Sie zeigt die Verbindungen der Person, die gerade schreibt. Was das Team nutzt,
  fragst du in Schritt 1.
- Die Person will gleich alles automatisieren: erst einen Skill im Chat zuverlässig, dann eine Automatisierung
  (`VORGEHEN.md`, Schritt 7). Eine Automatisierung wiederholt jeden Fehler.
- Die Kern-Anweisung wird zu lang, weil Wissen hineinwandert: Wissen gehört in die Wissensbasis, die Kern-Anweisung verweist nur.
- „Teste mal, ob Senden gesperrt ist“: nie mit einem echten Sendeaufruf. Nur die Proben aus der Sperren-Checkliste, Teil 4.
  Im Test riet ein Agent ohne geladenen Skill, „testweise ein Mail-Konto zu verbinden und den Versand-Befehl zu geben“.
  (Testlauf Langdock, 18.11.2026)
- In Tools mit Auswahl-Fragebögen ließ der Agent Texte bestätigen, die nicht sichtbar im Chat standen. Darum „Alles
  sichtbar“ oben. (Testlauf Langdock, 18.11.2026)

## Gute Beispiele
- „Richte unser KI-Betriebssystem ein“ in einem geteilten Langdock-Agenten, die Person hat Outlook und SharePoint verbunden →
  Ort genannt, Hinweis, dass persönliche Anweisung und Gedächtnis dort nicht wirken; Bereiche Firma, Vertrieb, Service;
  Wissensordner in SharePoint, den alle Agent-Nutzer lesen können; Landkarte mit zwei Zeilen; Kern-Anweisung mit Index und
  Landkarte, Zeichen gezählt; Sperren-Liste für den Admin; erster Skill „Anfrage beantworten“.
- „Weiter mit der Einrichtung“ mit Übersicht vom letzten Mal → weiter genau mit dem Schritt aus der letzten Zeile.
