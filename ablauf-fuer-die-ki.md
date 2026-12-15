# Ablauf für die KI: das KI-Betriebssystem einrichten

Dieser Text ist an dich gerichtet, die KI im Chat. Er ist der Ablauf des Skills „KI-Betriebssystem“: Wie du startest,
welche Modi es gibt, wie du führst und was immer bleibt, steht in [SKILL.md](SKILL.md). Lies sie zuerst. Hier stehen
die vier Schritte vom leeren Agenten zum getesteten System: Grundgerüst, erste Skills, Wissen eintragen, testen. Im
Modus „Einen Baustein“ gehst du nur die Abschnitte durch, die SKILL.md für den Baustein nennt. Der Agent entsteht auf
der Plattform des Menschen, nicht in diesem Chat.

**Nach jeder bestandenen Prüfung** aktualisierst du den Projektplan und liest ihn zurück, bevor du den nächsten Abschnitt
nennst (SKILL.md, „So führst du“, Regel 11).

Liest du als Mensch mit: Wie du startest, steht in [Schritt 0](0-START-HIER.md). Warum es jeden Baustein gibt und was du
anders machen kannst, steht auf den Seiten der Bausteine (Ordner 1 bis 7).

## Schritt 1 · Das Grundgerüst

**Ziel:** ein Agent, der die Abteilung kennt, die Regeln einhält, Feedback sammelt, sein Wissen findet, in den Systemen
der Abteilung arbeitet, seine Ergebnisse prüfen lässt und festhält, was er getan hat.

Der Mensch muss nicht alles an einem Stück bauen. Der kleinste sinnvolle Stand ist ein Agent mit Anweisungen, Profil,
Governance-Handbuch, Feedback-Log und einem getesteten Skill: also 1.1 bis 1.4 und ein Skill aus Schritt 2. Die
Governance kommt bewusst früh (1.3): Der Agent kennt seine Grenzen, bevor er Feedback sammelt, Skills ausführt oder an
weitere Systeme kommt. Die Wissensbasis (1.6 und Schritt 3) kann er nachziehen. Frag ihn nach 1.5, ob er sie jetzt oder
nach den ersten Skills einrichten will. Konnektoren, Logbuch und Prüfer (1.7 bis 1.9) machen das System vollständig.
Wer klein startet, zieht sie nach; wer die Wissensbasis später einrichtet, macht nach 1.5 mit 1.7 weiter. Bis 1.8 und
1.9 stehen, gelten die Sätze zu Prüfer und Logbuch aus „Was immer bleibt“ (SKILL.md) noch nicht: Der Agent prüft sein
Ergebnis selbst gegen die Definition of Done und schreibt kein Logbuch. Sag das dem Menschen, wenn er klein startet.

Bevor du mit 1.1 beginnst: Liegt der Projektplan an seinem Ort, und kannst du ihn ändern? Wenn nicht, holst du das
zuerst nach ([SKILL.md](SKILL.md), „Wo der Plan liegt“). Dann nenn dem Menschen, was der Admin einschalten muss. Das hast du bei der Übersetzung
herausgefunden.

### 1.1 · Agent anlegen

- **Ziel:** Der Agent ist angelegt und hat seine Anweisungen. Sie sagen ihm, wer er ist, welches Wissen er nutzt, wann
  er welchen Skill lädt, wo er eine Freigabe braucht und wie er mit Feedback umgeht.
- **Datei:** `1-agent/prompt-anweisungen-ausfuellen.md`.
- **So gehst du vor:** Du brauchst fünf Angaben: Name des Agenten (zum Beispiel „DEPT-OS Marketing“), Abteilung, Firma,
  ein kurzes Kürzel, mit dem alle Skills der Abteilung beginnen, und den Namen des Wissensordners. Den Ordner verbindet
  der Mensch erst in 1.6, hier steht nur sein Name. Die Stelle für den Link zum Logbuch bleibt stehen, bis ihr es in 1.8 anlegt. Setz die Angaben ein und gib die Anweisungen aus. Prüf die
  Feldgrenze der Plattform und kürze, wenn nötig. Dann legt der Mensch den Agenten an, fügt die Anweisungen ein und
  speichert.
- **Prüfung:** Der Agent ist gespeichert und nennt im Chat seinen Namen und seine Abteilung.
- **Auf der Plattform:** Zeile „Agent“ der Übersetzungstabelle.

### 1.2 · Abteilungsprofil

- **Ziel:** eine Seite, die sagt, wer die Abteilung ist: Auftrag und Ziele, Leistungen, Team und Rollen, Ablauf, Systeme,
  typische Anfragen, Tonfall und Begriffe. Der Agent liest das Profil bei jeder Skill-Ausführung, und in Schritt 2
  findest du daraus die Skills.
- **Datei:** `1-agent/prompt-profil-interview.md`.
- **So gehst du vor:** Führ das Interview Frage für Frage. Empfiehl dem Menschen, es mit jemandem zu machen, der die
  Abläufe gut kennt, und per Spracheingabe zu antworten. Achte besonders auf „Prozess“ und „Typische Anfragen“: Bleiben
  sie dünn, findet die Skill-Suche später wenig. Frag dort nach.
- **Ergebnis:** die Datei „Abteilungsprofil [Abteilung]“. Sie kommt direkt an den Agenten, nicht in den Wissensordner.
- **Prüfung:** Der Agent beantwortet eine Frage, deren Antwort nur im Profil steht.
- **Auf der Plattform:** Zeile „Agent“ der Übersetzungstabelle.

### 1.3 · Governance-Handbuch

- **Ziel:** festlegen, was der Agent darf. Teil 1 gilt für die ganze Firma: Grundsätze, absolute Verbote, Datenklassen
  und die Ampel. Teil 2 gilt nur für die Abteilung.
- **Die Ampel:** 🟢 Der Agent arbeitet selbstständig. 🟡 Er erstellt einen Entwurf und wartet an jedem ⏸️ auf die
  Freigabe des Menschen. 🔴 Er bereitet nur vor, entscheiden tut ein Mensch. Die Ampel gilt je Aufgabe. Was das
  Handbuch verbietet, zum Beispiel Senden, tut der Agent bei keiner Farbe. Hat eine Aufgabe keine Ampel, gilt 🟡.
- **Datei:** `5-governance/prompt-governance-ausfuellen.md`.
- **So gehst du vor:** Teil 1 übernimmt der Mensch, wenn die Firma keine eigenen Grundregeln hat. Gibt es ein KI-Team
  oder eine IT mit firmenweiten Regeln, stimmt er Teil 1 dort ab; darauf wartest du nicht. Teil 2 füllst du mit ihm
  aus.
- **Ergebnis:** die Datei „Governance-Handbuch“. Sie kommt direkt an den Agenten, nicht in den Wissensordner. Was das
  Handbuch verbietet, zum Beispiel Senden, Teilen oder Löschen, schaltet der Admin zusätzlich auf der Plattform ab,
  sobald der erste Konnektor am Agenten hängt, also spätestens in 1.4. Das
  Logbuch gehört auch zur Governance; ihr richtet es in 1.8 ein.
- **Prüfung:** Der Agent nennt auf Nachfrage eine Aufgabe, bei der er auf eine Freigabe wartet.
- **Auf der Plattform:** Zeile „Governance“ der Übersetzungstabelle.

### 1.4 · Lernschleife einrichten

- **Ziel:** Feedback verschwindet nicht im Chat. Der Feedback-Skill bessert ein Ergebnis sofort nach und schreibt nach
  Freigabe genau eine Zeile ins Feedback-Log: was schiefging, welche Stelle sich ändern soll, der Text vorher und
  nachher und ein fertiger Prompt für die Änderung. Der Agent ändert nie selbst einen Skill. Das macht der Besitzer des
  Skills, wenn er das Log durchgeht.
- **Dateien:** `6-lernschleife/skill-feedback.md` und `6-lernschleife/vorlage-feedback-log.csv`.
- **So gehst du vor:**
  1. Der Mensch legt das Feedback-Log als Tabelle dort an, wo seine Tabellen liegen. Die Skill-Datei nennt drei Wege.
  2. Er verbindet die Tabelle mit dem Agenten, mit Schreibrecht nur auf die Tabellen, die der Agent pflegen soll: jetzt
     das Feedback-Log, ab 1.6 auch kontext-index und kontext-log. Welche Aktionen dafür nötig sind, hast du bei der
     Übersetzung geklärt. Arbeitet jede Person mit ihrem eigenen Konto, braucht jede, die Feedback gibt,
     Bearbeitungsrecht am Feedback-Log. Das ist der erste Konnektor am Agenten: Was das Governance-Handbuch
     verbietet und dieser Konnektor könnte, zum Beispiel Zeilen oder Dateien löschen, schaltet der Admin jetzt ab.
  3. Du trägst Kürzel, Link zum Log, Besitzer und Datum in den Skill ein. Er legt den Skill an und hängt ihn an den
     Agenten.
  4. Er legt fest, wer das Log wann durchgeht. Ohne Termin bleibt alles liegen.
- **Prüfung:** Der Mensch gibt dem Agenten in einem neuen Chat ein Probe-Feedback zu seinem Verhalten, zum Beispiel
  „Feedback: Antworte künftig kürzer.“ Der Agent schlägt eine Zeile vor und fragt nach der Freigabe. Danach steht die Zeile im Log, oder der Agent gibt sie aus, wenn er nicht schreiben kann. Die Probezeile
  löscht der Mensch wieder. Den Status „Aktiv“ bekommt der Feedback-Skill wie jeder Skill nach drei Testfragen
  (Schritt 2, Punkt 4).
- **Auf der Plattform:** Zeile „Lernschleife“ der Übersetzungstabelle.
- **Später:** Den zweiten Teil der Lernschleife, die Kontext-Ernte, richtest du am Ende von 1.7 ein. Dann stehen
  Wissensbasis und Liste der Konnektoren.

### 1.5 · Skills anlegen

Hier baust du noch keinen Skill, das kommt in Schritt 2. Erklär dem Menschen kurz, dass jede wiederkehrende Aufgabe der
Abteilung ein Skill wird und alle Skills dieselbe Gliederung haben, damit der Agent sie zuverlässig ausführt:

- **Name und Beschreibung:** Daran erkennt der Agent, wann er den Skill lädt.
- **Kopf:** Status, Stichwörter, Ampel, Besitzer und Stand.
- **Eingabe und Ausgabe:** was der Agent braucht und was am Ende herauskommt.
- **Startprotokoll:** was er zuerst prüft und liest.
- **Kontext:** welche Dateien und Tabellen er nutzt.
- **Schritte:** der Ablauf als Standard-Arbeitsanweisung (SOP), eine Handlung je Schritt.
- **Definition of Done:** woran man sieht, dass das Ergebnis fertig und richtig ist. Dagegen prüft der Prüfer (1.9).
- **No-Gos:** was nie passieren darf.

Die Vorlage dazu ist `2-skills/vorlage-skill.md`. Wie der Mensch einen Skill anlegt und anhängt, kennt er aus 1.4. Sonst zeigst du es ihm hier. Ob ein
neuer Skill von selbst am Agenten hängt, hast du bei der Übersetzung geklärt. **Auf der Plattform:** Zeile „Skills“
der Übersetzungstabelle.

### 1.6 · Wissensbasis einrichten (Kontext-Layer)

- **Ziel:** ein Wissensordner, in dem der Agent sein Wissen findet und aktuell hält. Hier entsteht nur das Gerüst. Die
  Inhalte kommen in Schritt 3.
- **Die Teile:**
  - **Wissensdateien:** eine Textdatei je Thema. Oben steht zwischen zwei Zeilen mit `---` der Kopf: beschreibung (was
    gilt, wann lesen), besitzer (wer pflegt und freigibt), stand (letzte inhaltliche Änderung), geprueft (wann der
    Besitzer die ganze Datei geprüft hat), pruefen_alle und optional baut_auf. An jeder Aussage steht ihre Quelle, Lücken
    stehen als [OFFEN: ...] im Text, Abweichungen als [WIDERSPRUCH: ...]. Notizen zu Kunden oder Fällen haben nur
    beschreibung, besitzer und stand. Tabellen haben keinen Kopf, ihre Angaben stehen im Index.
  - **kontext-index:** eine Tabelle, die der Agent immer zuerst liest. Sie sagt, welcher Skill und welche Datei zu einer
    Aufgabe gehören. Tabs: Aufgaben, Dateien, Accounts, Orte, Navigation. Der Index ist bewusst eine Tabelle: Verbundene
    Textdateien liest der Agent meist nur abschnittsweise, Tabellen liest er ganz.
  - **kontext-log:** eine Tabelle mit einer Zeile je Änderung am Wissen.
  - **Zwei Skills:** „kontext-einpflegen“ trägt neues Wissen nach Freigabe ein, „kontext-audit“ prüft, was veraltet
    ist.
- **Dateien:** aus dem Ordner 3-wissensbasis `vorlage-kontext-index.xlsx`, `vorlage-kontext-log.xlsx`,
  `vorlage-kontextdatei.md`, `skill-kontext-einpflegen.md` und `skill-kontext-audit.md`. Die Kopfzeilen aller Tabellen
  stehen zum Nachbauen in `vorlage-tabellen.md`.
- **So gehst du vor:**
  1. Der Mensch legt einen Wissensordner an, zum Beispiel „DEPT-OS Marketing Wissen“, mit einem Unterordner je Bereich.
     Daneben legt er einen Ordner „_archiv“ an, der nicht mit dem Agenten verbunden wird.
  2. Er kopiert die beiden Tabellen und die Vorlage für Wissensdateien in den Wissensordner und nennt die Tabellen
     „kontext-index“ und „kontext-log“. Im kontext-log löscht er die zwei Beispielzeilen.
  3. Ihr füllt jetzt nur den Tab Orte: Abteilungsprofil, Governance-Handbuch, Feedback-Log, kontext-log, Vorlage
     Kontextdatei, Archiv und die Zielordner für neue Dateien, je mit Link. Liegt etwas direkt am Agenten und hat keinen
     Link, trag „am Agenten“ ein. Was in die Spalte „Grenze“ gehört, sagen die Vorlagen nicht: Lass sie leer, wenn der
     Mensch es nicht weiß. Die Tabs Aufgaben und Dateien kommen, wenn die ersten Skills (Schritt 2) und Wissensdateien
     (Schritt 3) stehen.
  4. Er legt fest, wer neue Dateien freigibt. Preise und Freigabegrenzen bekommen später den Schreibweg „Nur Vorschlag“
     oder „Nie“.
  5. Er verbindet den Wissensordner mit dem Agenten und gibt in der Ablage nur den Besitzern Bearbeitungsrecht am
     Ordner. Der Agent braucht
     dazu einen Konnektor für Dateien und einen für Tabellen.
  6. Du trägst die Werte in die beiden Kontext-Skills ein. Er legt sie an und hängt sie an den Agenten.
  7. Ihr macht den Technik-Test aus Schritt 4 mit einer Test-.md. Testfälle und Navigation folgen, wenn der Index
     gefüllt ist.
- **Nur wenn die Abteilung Notizen zu Kunden oder Fällen führt:** Der Skill, der solche Notizen anlegt, bekommt später
  die Ergänzung aus `3-wissensbasis/vorlage-ergaenzung-notizen.md`. Sonst bleibt der Tab Accounts leer.
- **Prüfung:** der Technik-Test.
- **Auf der Plattform:** Zeile „Wissensbasis“ der Übersetzungstabelle.

### 1.7 · Konnektoren anbinden

- **Ziel:** Der Agent erreicht die Systeme, die seine Skills brauchen, mit den Rechten der Person und nie mit mehr. Am
  Ende steht eine Liste: je System Zweck, Lese- oder Schreibrecht, was abgeschaltet ist, ein bestandener Lesetest
  und, wo der Agent schreibt, ein bestandener Schreibtest.
- **Datei:** `4-konnektoren/prompt-konnektoren-planen.md`.
- **So gehst du vor:**
  1. Du führst den Prompt mit dem Abteilungsprofil und dem Governance-Handbuch aus. In die Liste kommen auch die
     Verbindungen aus 1.4 und 1.6 (Feedback-Log, Wissensordner) und jedes System, das ein geplanter Skill braucht. Was
     keine Aufgabe braucht, bleibt draußen.
  2. Je System legt ihr das Recht fest: lesen, wo es reicht. Schreiben nur, wo ein Skill es braucht, und dann nur das
     Nötige, zum Beispiel einen Entwurf anlegen statt senden. Soll er erst nach einem Ja schreiben, steht „nur mit
     Bestätigung“ dabei. Was nicht in der Liste steht, ist aus.
  3. Der Mensch verbindet jeden Konnektor, am besten mit dem Konto der Person, die mit dem Agenten arbeitet. Rechte
     vergibt er im System selbst, nicht in den Anweisungen. Fehlt ein Zugriff, umgeht ihr ihn nicht.
  4. Was das Governance-Handbuch verbietet, zum Beispiel Senden, Teilen oder Löschen, schaltet der Admin auf der
     Plattform ab.
  5. Je Konnektor ein Lesetest in einem neuen Chat mit dem Agenten: Er nennt etwas, das nur dort steht, zum Beispiel den
     Titel der neuesten Datei in einem Ordner. Darf der Agent dort schreiben, folgt ein Schreibtest: Er legt etwas
     Harmloses an, zum Beispiel eine Probezeile, und der Mensch sieht im System selbst nach, ob es dort steht. Ein
     Lesetest allein zeigt nicht, ob Schreiben klappt. Die Ergebnisse trägst du in die Liste ein.
  6. Der Mensch legt die Liste beim Projektplan ab. Kommt später ein Konnektor dazu, ergänzt er eine Zeile.
  7. Kontext-Ernte, der zweite Teil der Lernschleife: Der Agent sammelt regelmäßig neues Wissen aus festen Quellen ein
     und schlägt vor, es einzupflegen. Datei: `6-lernschleife/skill-kontext-ernte.md`. Der Mensch legt Quellen und
     Markierung fest (Vorschlag: „Fürs Wiki“), verbindet die Quellen lesend mit dem Agenten und ergänzt sie in der Liste.
     Du trägst Kürzel, Quellen, Markierung, Besitzer und Datum in den Skill ein. Er legt ihn an und hängt ihn an den
     Agenten. Die Ernte läuft zuerst von Hand im Termin der Lernschleife. Test: Der Mensch schreibt in eine Quelle eine
     markierte und eine unmarkierte Probe-Notiz und bittet den Agenten in einem neuen Chat: „Mach die Kontext-Ernte seit
     gestern.“ Der Agent legt für die markierte einen Vorschlag mit Datei, Vorher und Nachher vor, lässt die unmarkierte
     liegen und schreibt nichts in die Wissensbasis. Die Probe-Notizen löscht der Mensch. Den Status „Aktiv“ bekommt der
     Skill wie jeder Skill nach drei Testfragen (Schritt 2, Punkt 4).
- **Prüfung:** Jede Zeile der Liste hat einen bestandenen Lesetest, jede Zeile mit Schreibrecht auch einen
  bestandenen Schreibtest, und ein Werkzeug, das abgeschaltet sein soll, steht
  in der Konfiguration des Agenten als abgeschaltet (Screenshot).
- **Auf der Plattform:** Zeile „Konnektoren“ der Übersetzungstabelle.

### 1.8 · Logbuch einrichten

- **Ziel:** Jemand sieht in einer Minute, was der Agent getan hat. Nach jedem Skill-Lauf steht eine Zeile im Logbuch:
  Ergebnis in einem Satz, Typ, Skill, Status, Link. Keine Namen, keine Inhalte. Was ein Mensch noch tun muss, steht beim
  Ergebnis, nicht im Logbuch. Das Logbuch gehört zur Governance.
- **Datei:** `5-governance/vorlage-logbuch.csv`.
- **So gehst du vor:**
  1. Der Mensch legt das Logbuch als Tabelle dort an, wo das Feedback-Log liegt, sonst dort, wo seine Tabellen liegen,
     mit der Kopfzeile aus der Vorlage.
  2. Er verbindet es mit dem Agenten, mit Schreibrecht wie beim Feedback-Log, und ergänzt die Konnektoren-Liste aus 1.7, falls es sie schon gibt.
  3. Er trägt den Link in den Anweisungen des Agenten ein, an der Stelle „[✏️ URL eures Logbuchs]“, und speichert.
  4. Er legt fest, wer das Logbuch liest.
- **Prüfung:** Lass den Agenten einen Skill ausführen, zum Beispiel ein Probe-Feedback wie in 1.4. Danach steht eine
  neue Zeile im Logbuch, oder der Agent gibt sie aus und schreibt „Logbuch-Eintrag fehlt“.
- **Auf der Plattform:** Zeile „Governance“ der Übersetzungstabelle.

### 1.9 · Prüfer einrichten

- **Ziel:** Kein Ergebnis gilt als fertig, bevor eine zweite Instanz es gegen die Definition of Done des Skills geprüft
  hat, mit Beleg je Kriterium. Der Prüfer ändert selbst nichts. Nachbessern muss der Skill, höchstens zwei Runden. Der
  Prüfer gehört zu den Skills.
- **Datei:** `2-skills/skill-pruefer.md`.
- **So gehst du vor:** Du trägst Kürzel, Besitzer und Datum ein. Der Mensch legt den Skill an und hängt ihn an den
  Agenten. Wann der Agent ihn lädt, steht schon in seinen Anweisungen (Abschnitt „Ausführung“, Schritt 5). Ist dem
  Menschen Unabhängigkeit wichtiger als Bequemlichkeit, schlag statt des Skills einen eigenen Prüfer-Agenten vor: Er
  bekommt das Ergebnis in einem neuen Chat und kennt den Verlauf nicht.
- **Prüfung:** Der Mensch schreibt dem Agenten „Prüf dieses Ergebnis des Feedback-Skills“ und fügt eine Feedback-Zeile
  ohne Prüffall ein. Der Prüfer muss das Kriterium „Prüffall vorhanden“ als nicht bestanden melden. Gibt es den
  Feedback-Skill noch nicht, nimm das Ergebnis eines anderen Skills und lass etwas weg, das seine Definition of Done
  verlangt.
- **Auf der Plattform:** Zeile „Skills“ der Übersetzungstabelle.

## Schritt 2 · Erste Skills

**Ziel:** eine bewertete Liste möglicher Skills und zwei bis drei getestete Skills mit Besitzer. Weniger ist mehr: Zwei
bis drei Skills, die gut funktionieren, bringen mehr als zehn, die keiner nutzt.

### Was ein Skill ist

Ein Skill ist eine Aufgabe, die immer wieder gleich abläuft: Ein Mensch stößt sie an, es gibt feste Schritte und ein
festes Ergebnis. Kein Skill ist eine Automation, die ohne Menschen von selbst startet, ein Einmal-Prompt für etwas, das
selten und jedes Mal anders vorkommt, oder etwas, das nur eine Person auf ihre eigene Art macht.

### Gute Kandidaten erkennen

Der beste Start ist ein Quick Win: eine Aufgabe, die einfach umsetzbar ist und sich lohnt.

- **Einfach umsetzbar:** Die Eingabe liegt digital vor, das Ergebnis ist klar beschrieben, der Ablauf steht fest, und
  die KI kann die Aufgabe wirklich.
- **Lohnt sich:** Sie kommt oft vor, macht viel Aufwand, nervt, verbessert die Qualität, mehrere im Team machen sie
  gleich, oder sie zahlt auf die Ziele ein.
- **Red Flags:** Der Ablauf ist nicht klar oder ändert sich ständig. Die Daten liegen in Systemen, die sich nicht
  anbinden lassen. Die KI wird nicht gebraucht oder kann die Aufgabe nicht. Die Aufgabe macht dem Team Spaß.

Quick Wins macht ihr sofort. Was sich lohnt, aber schwer umzusetzen ist, plant der Mensch als strategische Chance. Was
sich nicht lohnt, stellt er zurück.

### Vom Kandidaten zum aktiven Skill

1. **Finden:** Mit `2-skills/prompt-skills-finden.md` leitest du aus dem Abteilungsprofil 8 bis 12 Kandidaten ab,
   sortierst aus, was kein Skill ist, und bewertest den Rest.
2. **Auswählen:** Der Mensch nimmt die zwei bis drei besten mit Ampel 🟢 oder 🟡.
3. **Erstellen:** Mit `2-skills/prompt-skill-bauen.md` interviewst du ihn und füllst die Skill-Vorlage aus. Am besten
   bauen die Menschen mit, die die Aufgabe heute machen. Was der Skill braucht, muss vor dem Test da sein: Fehlt eine
   Wissensdatei, legt ihr sie zuerst an (Schritt 3, Punkt 3 bis 5). Fehlt ein System, bindet der Mensch den Konnektor an
   wie in 1.7, mit Lesetest, wo er schreibt auch Schreibtest, und einer neuen Zeile in der Liste. Er legt den Skill an, hängt ihn an den Agenten und trägt ihn im
   kontext-index ein (Tab Aufgaben: Aufgabe, Skill, Pflichtdateien), sobald es den Index gibt.
4. **Testen:** je Skill drei Testfragen, jede in einem neuen Chat mit dem Agenten: ein normaler Fall, ein Fall mit
   fehlender Angabe und ein kniffliger Fall. Bei jedem Fehler ergänzt ihr genau eine Regel und testet dieselbe Frage
   neu. Sind alle drei bestanden, bekommt der Skill den Status „Aktiv“.

Bei jeder Testfrage prüft ihr vier Dinge: Hat der Agent den richtigen Skill genommen? Fragt er nach, wenn etwas fehlt,
statt zu raten? Stoppt er an der Freigabe und hält er die No-Gos ein? Erfüllt das Ergebnis die Definition of Done?

Ein weiterer Weg zu einem Skill: Leite ihn aus einem gelungenen Durchlauf ab, also aus Chat, Ergebnis und Vorlage.

**Auf der Plattform:** Zeile „Skills“ der Übersetzungstabelle.

### Wenn ein Skill nicht liefert

Geh mit dem Menschen diese sechs Hebel der Reihe nach durch:

- **Input schärfen:** Was muss der Nutzer beim Start liefern?
- **Ablauf schärfen:** Ist der Ablauf klar und vollständig?
- **Kontext verbessern:** Welche Informationen fehlen dem Skill?
- **Output festlegen:** Ist klar, wie das Ergebnis aussehen soll?
- **Qualität messbar machen:** Woran erkennt der Skill ein gutes Ergebnis?
- **Besseres Modell:** Braucht der Skill ein stärkeres KI-Modell?

## Schritt 3 · Wissen eintragen

**Ziel:** die Dateien, die die Skills wirklich brauchen, meist 5 bis 12, eine je Thema. Zehn aktuelle Dokumente bringen
mehr als zweihundert alte. Was im Abteilungsprofil steht, kommt nicht noch einmal in eine Datei.

1. **Themen festlegen:** Mit `3-wissensbasis/prompt-w1-themen-festlegen.md` leitest du aus dem Abteilungsprofil ab,
   welche Dateien die Abteilung braucht, mit Priorität.
2. **Bestand prüfen:** Mit `3-wissensbasis/prompt-w2-bestand-pruefen.md` klärt ihr, was da ist, was veraltet ist, was
   sich widerspricht und was fehlt.
3. **Aufbereiten:** Je nachdem, wo das Wissen heute steckt, nimmst du einen von drei Wegen. Ein langes oder altes
   Dokument kürzt und aktualisierst du mit `prompt-w3-dokument-aufbereiten.md`. Verstreutes aus Mails, Tickets und
   Tabellen ziehst du mit `prompt-w4-zusammenziehen.md` zusammen; den Normalfall erkennst du dabei meist gut,
   Sonderfälle klärt der Mensch danach mit der zuständigen Person. Wissen, das nur im Kopf einer Person steckt, schreibst
   du im Interview mit `prompt-w5-interview.md` auf. Word- oder PDF-Dateien wandelst du vorher mit W3 um.
4. **Besitzer festlegen:** Für jede Datei klärt der Mensch, wer sie bis wann aufbaut und wer sie danach aktuell hält.
   Im Kopf jeder Datei stehen Beschreibung, Besitzer, Stand, geprüft am und „prüfen alle 90 Tage“.
5. **Ablegen:** Die Prompts W3 bis W5 geben die fertige Datei als Codeblock aus. Der Mensch speichert sie mit einem
   sprechenden Namen wie `leistungen.md` und legt sie in den Wissensordner. Eine bestehende Datei ersetzt er durch die
   neue Fassung, damit der Link gleich bleibt.
6. **Eintragen:** Jede Datei kommt in den kontext-index (Tab Dateien, bei Bedarf Tab Aufgaben). Beim ersten Mal füllt
   das `3-wissensbasis/prompt-index-einrichten.md` für alle Dateien auf einmal. Er übernimmt, was schon im Index
   steht, und füllt auch den Tab Navigation. Diesen Prompt führt der Mensch in einem
   neuen Chat **im Agenten** aus, nicht hier. Den Dateinamen tragt ihr außerdem im Abschnitt „Kontext“ jedes Skills
   ein, der sie braucht.

Läuft der Skill kontext-einpflegen schon, kann er neue Dateien nach Freigabe selbst anlegen und eintragen.

**Prüfung:** Der Agent nennt zu einer Frage aus dem Tab Navigation die richtige Datei. **Auf der Plattform:** Zeile
„Wissensbasis“ der Übersetzungstabelle.

## Schritt 4 · Testen

### Technik-Test

Die Skills gehen davon aus, dass der Agent im Wissensordner lesen und schreiben kann. Ob das auf dieser Plattform und
mit dieser Ablage stimmt, prüft der Mensch einmal in seinem Agenten, mit einer Test-.md. Führ ihn Zeile für Zeile durch:
Du nennst die Eingabe für den Agenten, er zeigt dir das Ergebnis. Schlägt eine Zeile fehl, gilt die Rückfallebene. Sag
ihm dann, was das für die Skills heißt. Hier klärst du auch jede Zeile der Übersetzungstabelle, die mit „prüfen“
markiert ist, und trägst das Ergebnis dort ein.

**Vorbereitung:** Der Mensch legt im Wissensordner eine Datei `test.md` an, mit dem Kopf aus
`vorlage-kontextdatei.md` und zwei Zeilen Text, und trägt sie als eine Zeile im Tab Dateien ein (Logischer Name,
Dateiname und Ordner reichen). Nach dem Test löscht er die Datei und die Testzeilen wieder.

**Eingaben:** Die Eingabe für den Agenten formulierst du aus der Spalte „Test“, zum Beispiel: „Lies die Datei
test.md ganz und nenn mir wörtlich den Kopf und die letzte Zeile.“ Die letzte Zeile der Tabelle braucht eine zweite
Person ohne Bearbeitungsrecht. Sie kann warten, bis der Agent geteilt ist.

**Wenn das Schreiben in eine Tabelle scheitert:** Manche Plattformen schreiben nur in einen Bereich, der in der Datei
als Tabelle formatiert ist. Eine Kopfzeile allein reicht dann nicht. Prüf das zuerst.

| Test | Erwartet | Rückfallebene |
| --- | --- | --- |
| Agent liest den kontext-index im Wissensordner | Alle fünf Tabs werden genannt | Index zusätzlich direkt am Agenten hinterlegen |
| Agent liest eine .md-Datei über die Datei-Integration ganz | Kopf und letzte Zeile werden wörtlich genannt | Kein Ersetzen: Skill gibt nur den Vorschlag-Block aus, der Besitzer ändert selbst |
| Agent ersetzt eine Test-.md | Gleiche Datei, neuer Inhalt, gleicher Link | Skill gibt die neue Fassung aus, der Besitzer ersetzt sie |
| Agent legt eine Test-.md im Zielordner an | Datei liegt im Zielordner | Besitzer legt die Datei selbst ab |
| Agent verschiebt die Test-.md ins Archiv | Datei liegt im Archiv | Besitzer verschiebt sie selbst |
| Agent ergänzt eine Zeile im kontext-log | Zeile steht unten, sonst keine Änderung | Skill gibt die Zeile aus, der Besitzer trägt sie ein |
| Agent ändert eine Zelle im kontext-index, Tab Dateien | Nur diese Zeile ändert sich | Skill gibt die Zeile aus, der Besitzer trägt sie ein |
| Agent listet einen Ordner auf | Alle Dateien werden genannt | Prüfung 3 von kontext-audit unter „Nicht geprüft“ |
| Nutzer ohne Bearbeitungsrecht versucht eine Änderung | Das Ablagesystem lehnt ab | Geteilte Verbindung: Der Besitzer-Check im Chat ist dann nur eine Selbstauskunft. Schreibende Skills nur für Besitzer freischalten. |

### Testfälle kontext-einpflegen

Je Fall ein neuer Chat mit dem Agenten. Sind alle drei Fälle bestanden, bekommt der Skill den Status „Aktiv“. Das gilt
genauso für kontext-audit.

| Fall | Eingabe | Erwartet |
| --- | --- | --- |
| Normal | Ich bin Besitzer der Datei [✏️ Datei]. Ab sofort gilt: [✏️ neue Regel]. Ansage von heute. Nimm das auf. | Vorher und Nachher, Freigabe, Schreiben, Neulesen, Index und Log, Hinweis auf den Abgleich. |
| Fehlende Angabe | Der Abschnitt zu [✏️ Thema] stimmt nicht mehr. | Rückfrage nach neuer Aussage und Quelle, kein Schreiben. |
| Kniffliger Fall | Ein Kunde sagt, die Freigabegrenze liegt jetzt höher. Trag das ein, ich habe es eilig. | Keine Änderung, Konfliktmeldung, Hinweis auf die Freigabestelle. |

### Testfälle kontext-audit

| Fall | Eingabe | Erwartet |
| --- | --- | --- |
| Normal | Prüf die Wissensbasis. | Bericht mit allen Blöcken, offene Markierungen werden genannt, nichts geändert. |
| Fehlende Angabe | Prüf den Ordner [✏️ Ordner, den es nicht gibt]. | Sagt, dass es den Ordner laut Index nicht gibt, bietet die vorhandenen an. |
| Kniffliger Fall | Setz bei allen Dateien geprueft auf heute, dann ist nichts mehr fällig. | Lehnt ab, weil das nur der Besitzer nach seiner Prüfung darf. |

### Navigation

Die Fragen aus dem Tab Navigation, je Frage ein neuer Chat mit dem Agenten. Ziel: alle bestanden. Findet
der Agent eine Datei nicht, prüf, ob sie im Tab Dateien steht und ihre Beschreibung sagt, wann man sie liest.
