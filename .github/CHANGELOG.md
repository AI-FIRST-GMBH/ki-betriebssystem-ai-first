# Changelog

Je Stand: Datum und was neu ist.

## 02.12.2026 · Konnektoren mit Schreibtest, Bestätigung und Ausschluss
Der eigene Schritt 1.4 „Integrationen und Aktionen festlegen“ vom selben Tag geht im Baustein Konnektoren auf. Es gilt
die Fassung mit sieben Bausteinen. Drei Regeln daraus kommen in die Konnektoren:

- Schreibtest: Wo der Agent schreiben darf, gilt ein Konnektor erst mit bestandenem Schreibtest als angebunden. Anlass:
  Ein Agent las das Feedback-Log fehlerfrei und konnte trotzdem nicht hineinschreiben
- „nur mit Bestätigung“ als Recht zwischen lesen und frei schreiben
- „Was nicht in der Liste steht, ist aus.“
- Geändert: `4-konnektoren/README.md`, Vorlage und Prompt (neue Spalte „Schreibtest“), Ablauf 1.7 und Schritt 2
- Test: `test_konnektoren_mit_schreibtest_bestaetigung_und_ausschluss`
- Nicht getestet: ein Lauf des Skills mit dem Schreibtest auf einer Plattform

## 02.12.2026 · Sieben Bausteine wie in der Akademie
Entscheidung Felix: Akademie und Repository haben dieselben sieben Bausteine in derselben Reihenfolge, damit zwischen
Erklärung und Bauplan keine Lücke bleibt. Agent, Skills, Wissensbasis, Konnektoren, Governance, Lernschleife,
Automatisierungen.

- Konnektoren sind neu ein Baustein: `4-konnektoren/` mit README (Frage „Wo arbeitet er?“), Vorlage
  `vorlage-konnektoren.md` (Liste mit Zweck, Recht, Abgeschaltetem und Lesetest) und Prompt
  `prompt-konnektoren-planen.md`. Der Satz „Die Tools im Bild sind kein Baustein“ ist gestrichen
- Prüfer gehört zu den Skills: `7-pruefer/skill-pruefer.md` liegt jetzt in `2-skills/`, die README des Prüfers ist als
  Abschnitt „Der Prüfer: Stimmt das Ergebnis?“ in die Skills-README eingearbeitet
- Logbuch gehört zur Governance: `6-logbuch/vorlage-logbuch.csv` liegt jetzt in `5-governance/`, die README des
  Logbuchs ist als Abschnitt „Das Logbuch: Was hat er getan?“ in die Governance-README eingearbeitet
- Ordner neu nummeriert: `4-governance` → `5-governance`, `5-lernschleife` → `6-lernschleife`, `8-automatisierungen` →
  `7-automatisierungen`. Alles mit `git mv`, die Historie bleibt
- Ablauf: neuer Abschnitt 1.7 „Konnektoren anbinden“ nach der Wissensbasis. Logbuch heißt jetzt 1.8, Prüfer 1.9. Die
  Governance bleibt bei 1.3, also vor Lernschleife, Skills und Konnektoren
- `SKILL.md`: Übersetzungstabelle mit sieben Zeilen, Projektplan mit 1.7 bis 1.9, beide Modus-Tabellen, „Was immer
  bleibt“ mit sieben Sätzen (Skills und Governance tragen die Sätze von Prüfer und Logbuch mit)
- Platz geschaffen, damit `SKILL.md` unter 20.000 Zeichen bleibt (jetzt 19.991): Satz zu Plattformen ohne Skills unter
  „Was die Plattform können muss“ (steht in der Skills-README als Rückfallebene), doppelter Satz zu `prompt-` unter „Wo
  was liegt“
- README, Schritt 0, Vorgehen: Schaubild, Überschrift „Sieben Bausteine, sieben Fragen“, Tabelle und Verweise
- Tests: genau diese sieben Ordner in dieser Reihenfolge, Prüfer- und Logbuch-Abschnitt vorhanden, neues Paar
  Prompt/Vorlage bei den Konnektoren, drei alte Wortlaute im `WiderspruchTest`
- Nicht getestet: ein Lauf des Skills mit dem neuen Abschnitt 1.7 auf einer Plattform

## 30.11.2026 · Eigene Kopie eines Skills je Agent
Feras im Test mit Microsoft Copilot: Ein Skill aus dem Arbeitsbereich ließ sich im Agent Builder nicht anhängen, nur
hochladen. Laut Microsoft-Doku („Skills in declarative agents“, Stand 18.11.2026) ist „Reuse across agents“ nicht
unterstützt.

- `SKILL.md`, „Verbindungen klären“: Die KI klärt, ob sich ein vorhandener Skill auswählen lässt oder ob jeder Agent
  eine eigene Kopie braucht, die sie bei jeder Änderung überall nachzieht
- Platz geschaffen: Doppelter Satz zu „prüfen“ in „Verbindungen klären“ gestrichen (steht unter „Übersetzen“), ebenso
  „Kaum jemand baut das System an einem Stück“ (steht unter „Neu aufbauen“)

## 30.11.2026 · Frontier-Modell für die Einrichtung, „kein Zugriff“ nur mit Beleg
Feras im Test mit Microsoft Copilot: Die KI meldete „kein Zugriff“, obwohl er bestand.

- Schritt 0 empfiehlt das stärkste freigeschaltete Modell jetzt mit Grund und Beispiel („ein sogenanntes
  Frontier-Modell wie Claude Opus“), bewusst ohne Versionsnummer
- `SKILL.md`, neue Regel 12 in „So führst du“: Vor „kein Zugriff“ versucht die KI es mit dem Werkzeug und meldet es nur
  mit der Fehlermeldung
- Platz geschaffen: Klammer mit Windows- und Mac-Editor in Regel 10 gestrichen (ein Klickweg), ein Satz bei den Begriffen
  und der Hinweis für mitlesende Menschen in der Einleitung (sie kommen über die README zu Schritt 0)
- Tests: Schritt 0 nennt das Frontier-Modell ohne Versionsnummer, Regel 12 steht in `SKILL.md`. Beides einmal gebrochen

## 30.11.2026 · Plan nach jedem Schritt aktualisieren und zurücklesen
Feras: In Langdock hat die KI den Plan von selbst nach jedem Schritt aktualisiert, in Microsoft Copilot nicht. Regel 11
in „So führst du“ heißt jetzt „Projektplan nach jedem Schritt“: aktualisieren, zurücklesen, prüfen, ob der Schritt mit
Datum und Beleg auf „erledigt“ steht, erst dann der nächste. „Abhaken“ im Abschnitt Projektplan sagt dasselbe, und der
Kopf des Ablaufs erinnert daran. Test im `KlickwegTest`, einmal gebrochen, rot.

## 30.11.2026 · Bau-Assistent in der Konfiguration
Feras im Test mit Microsoft Copilot: Dort gibt es wie in Langdock einen Assistenten in der Konfiguration des Agenten,
dem man in eigenen Worten sagt, was angehängt werden soll. „Verbindungen klären“ fragt das jetzt ab, und die KI gibt
dem Menschen fertige Sätze dafür. Damit `SKILL.md` unter 20.000 Zeichen bleibt, entfallen zwei doppelte Sätze in „So
führst du“ (Regel 8 und 11, beides steht schon in Übersetzung und Projektplan). Test im `KlickwegTest`.

## 30.11.2026 · Der Projektplan kommt zuerst
Feras im Test mit Microsoft Copilot: Die KI legte den Plan nicht als Erstes in einer Integration an. Jetzt steht es an
mehreren Stellen, statt nur unten in „Wo der Plan liegt“:

- `SKILL.md`: ein Absatz in der Einleitung („Das Erste, was entsteht, ist der Projektplan … Bevor er dort liegt, baust
  du nichts, auch keinen Agenten.“), Punkt 5 in „So startest du“ ausgeschrieben, erste Zeile in den Schritten des Plans,
  die Beschreibung im Kopf sagt „legt als Erstes einen Projektplan in einer bearbeitbaren Datei an“
- Ablauf: Vor 1.1 prüft die KI, ob der Plan an seinem Ort liegt und sie ihn ändern kann
- Gestrichen, weil jetzt doppelt: der Schlusssatz von „Wo der Plan liegt“. Sonst wäre `SKILL.md` über 20.000 Zeichen
  gekommen, jetzt 19.933 (mit Kopf 20.936)
- Test: alle Stellen im `KlickwegTest`, einmal gebrochen, rot
- Nicht getestet: ob Copilot sich jetzt daran hält

## 26.11.2026 · kontext-einpflegen: Antwort des Besitzers genügt
Feras im Selbsttest: Der Agent schrieb nicht, weil er die Berechtigung des Besitzers „verlässlich“ prüfen wollte. Das
kann kein Agent, er sieht nicht, wer im Chat schreibt. Schritt 6 im Startprotokoll sagt jetzt: Die Antwort genügt, ob
geschrieben werden darf, entscheidet die Ablage über das Konto der Person. Scheitert das Schreiben, kommt der
Vorschlag-Block. Bei einem gemeinsamen Konto gilt für jede Datei „Nur Vorschlag“. Test im `VorlagenTest`.

## 26.11.2026 · kontext-pflege heißt jetzt kontext-audit
Feras: „kontext-einpflegen“ und „kontext-pflege“ klingen gleich, tun aber das Gegenteil. Der eine trägt nach Freigabe
ein, der andere prüft und ändert nichts. Der prüfende Skill heißt jetzt `kontext-audit`, passend zum Logbuch-Typ
„Audit“. „kontext-pruefen“ wäre zu nah am Prüfer gewesen. `kontext-einpflegen` bleibt.

- `3-wissensbasis/skill-kontext-pflege.md` heißt `skill-kontext-audit.md`, Skill-Name `[kürzel]-os-kontext-audit`
- Alle Verweise angepasst (SKILL.md, Ablauf, Vorgehen, Wissensbasis, Logbuch, Prüfer, kontext-einpflegen), dazu drei
  Stellen, die ihn kurz „Pflege“ nannten
- Im AI-OS von AI FIRST heißt der Skill weiter `kontext-pflege`

## 26.11.2026 · Hinweis auf Bau- und Testmodus
Feras im Selbsttest: Manche Plattformen nehmen Änderungen am Agenten nur in einem Bau- oder Bearbeitungsmodus an, nicht
im Testmodus. „Verbindungen klären“ fragt das jetzt ab, und die KI sagt es dem Menschen gleich. Test im `KlickwegTest`.

## 26.11.2026 · Testlauf der Modi „Einen Baustein“ und „Bestehendes Setup prüfen“ in Langdock
Stand 659596e, derselbe Testagent wie im dritten Lauf.

- „Einen Baustein“ mit „Bau mit mir den Prüfer“: Die KI erkennt den Modus, prüft die Voraussetzung (Agent steht, ein
  Skill mit Definition of Done) und fragt nach einem Plan. Der Mensch will keine Integration freigeben, sie gibt den
  Plan als Datei aus. Unter „Schritte“ stehen nur die Prüfer-Schritte. Den Prüfer-Skill baut sie aus
  `7-pruefer/skill-pruefer.md` mit Kürzel, Besitzer und Datum und fragt, ob die Anweisungen des Agenten ihn in
  „Ausführung“ Schritt 5 laden
- „Bestehendes Setup prüfen“ mit den echten Anweisungen eines älteren Testagenten (7.938 Zeichen, nur das Profil als
  Datei, kein Ordner, keine Integration, als Skill nur der Einrichtungs-Skill): Bericht je Baustein mit Urteil, Beleg
  aus den Anweisungen und Vorschlag. Richtig erkannt: Skills fehlen, Wissensordner fehlt, Handbuch fehlt, Logbuch
  fehlt, der Prüfer ist nur Selbstprüfung, Automatisierungen nicht prüfbar. Dazu drei Punkte zum Anfangen, Grenzen
  der Prüfung, nichts geändert
- Befund: Im Modus „Bestehendes Setup prüfen“ legt sie den Plan nicht von selbst an, sondern bietet ihn am Ende nur an.
  Laut `SKILL.md` gehören Bericht und Punkte in den Plan
- Berichtigt: Das „Stocken“ aus dem dritten Lauf war die Anzeige im Browser. Nach dem Neuladen stand die Antwort
  vollständig da

## 26.11.2026 · Dritter Testlauf in Langdock: Plan echt in Notion
Stand 659596e als ZIP neu importiert, am Testagenten getauscht und mit „Aktualisieren“ veröffentlicht. Fiktive
Abteilung wie im zweiten Lauf. Notion echt verbunden, der Plan liegt in einer neuen privaten Seite.

- Belegt: Die KI schlägt Notion vor, sagt, was der Mensch tun muss, und wartet. 1.1 hängt sie nicht mehr an
- Belegt: Mit Notion in der Nachricht legt sie den Plan selbst als private Seite an, liest ihn zurück und ändert eine
  Zeile zum Test. Erst dann nennt sie den ersten offenen Schritt. Unabhängig über Notion gelesen: Seite privat,
  Schritte als echte Tabelle mit Status als Wort
- Belegt: Nach „Vorher klären“ setzt sie den Status in Notion auf „erledigt“, mit Datum und Beleg, trägt die
  Governance-Zeile sofort nach und aktualisiert „Offen“. Unabhängig gelesen, stimmt
- Belegt: In einem neuen Chat reicht der Link. Sie liest den Plan aus Notion, macht bei 1.1 weiter und fragt nichts
  doppelt
- Befund (Langdock): Notion erreicht sie nur, wenn die Integration in der Nachricht steht (@Notion). Im Chat bleibt sie
  danach ausgewählt, ein neuer Chat braucht sie wieder. Jede Schreibaktion verlangt eine Bestätigung, beim Abhaken
  waren es drei
- Befund (Langdock): Lange Antworten stocken mitten im Satz und laufen nach rund einer Minute weiter
- Befund: In den Eckdaten steht „diese Notion-Seite (privat)“ statt des Links
- Nicht getestet: Schritte ab 1.1 auf der echten Plattform, die Modi „Einen Baustein“ und „Bestehendes Setup prüfen“

## 26.11.2026 · Wo der Plan liegt, geschärft nach dem zweiten Testlauf
- Fehlt der Zugriff, sagt die KI, wie der Mensch ihn gibt, und wartet. Zur Datei geht sie erst, wenn er sagt, dass es
  nicht geht oder er es nicht will
- Erst wenn der Ort feststeht, beginnt der erste Schritt
- Vorlage: „Stand: [Datum als TT.MM.JJJJ]“, weil zweimal „heute“ dastand
- Test: die drei Sätze im `KlickwegTest`, zwei davon einmal gebrochen, rot
- Nicht getestet: ob die KI sich in Langdock jetzt daran hält

## 26.11.2026 · Zweiter Testlauf in Langdock: Ablageort, Verbindungen, Verweise
Stand cf06296 als ZIP neu importiert, am Testagenten gegen den vorigen Skill getauscht. Fiktive Abteilung: Vertrieb
einer erfundenen AG, Dateien in Google Drive, Tabellen in Google Sheets, Doku in Notion. Sonnet 5.5.

- Befund (Langdock): Ein Skill, der am Agenten getauscht wird, steht dort als „1 offene Änderung“. Wirksam wird er erst
  mit „Aktualisieren“
- Belegt: Die KI fragt nach dem Plan „oder dem Link dazu“. Sie klärt die Verbindungen und markiert mit „prüfen“:
  hängt ein Skill von selbst am Agenten, kann ein Skill den Prüfer laden, gilt die Grenze von 30 Skills, arbeitet
  jede Person mit eigenem Konto
- Belegt: Für den Plan schlägt sie eine Notion-Seite vor, mit Begründung, ein Google Doc als Alternative und die
  Datei als Rückfallebene, und lässt den Menschen wählen
- Belegt: 1.1 baut sie wieder aus `1-agent/vorlage-anweisungen.md`, mit Prüfung
- Befund: Nach der Wahl „Notion“ springt sie ohne Versuch zur Rückfallebene („in dieser Sitzung kein Zugriff“), statt
  zu sagen, wie der Mensch ihr Zugriff gibt. Erst auf Nachfrage nennt sie den Weg: Notion im Chat hinzufügen, Konto
  verbinden, Seite für Langdock freigeben, dann Zugriff prüfen. Der Punkt „Zugriff herstellen“ greift also nicht von
  selbst
- Befund: In derselben Antwort folgt gleich 1.1. Das widerspricht „immer nur ein Schritt“
- Befund: „Stand: heute“ statt Datum, wie im ersten Lauf
- Nicht getestet: ob ihr Weg zu Notion stimmt (nicht verbunden, echter Workspace), das Abhaken in Notion

## 26.11.2026 · SKILL.md verweist auf jede Datei der Bausteine
Feras: Der Einrichtungs-Skill nannte nur die Ordner, keine Vorlage. Wenn er auf alles verweist, braucht kein Baustein
einen eigenen Skill.

- „Wo was liegt“ hat eine Tabelle je Baustein: README zuerst, dann jede Datei mit vollem Pfad und wofür sie ist, dazu
  der Abschnitt im Ablauf. Neu genannt sind auch die drei Vorlagen, die bisher nirgends für die KI standen, weil ihre
  Prompts sie wörtlich enthalten (`vorlage-anweisungen.md`, `vorlage-profil.md`, `vorlage-governance-handbuch.md`)
- Test: Jede Datei in einem Baustein-Ordner steht mit vollem Pfad in `SKILL.md`. Der bestehende Test prüft, dass jeder
  Pfad existiert. Gebrochen mit fehlendem Verweis, neuer Vorlage ohne Verweis und falschem Pfad, jeweils rot
- `SKILL.md` jetzt 19.179 Zeichen. Die Grenze im Test liegt bei 20.000

## 26.11.2026 · Wo der Plan liegt, wie alles zusammenhängt
Feras nach dem Testlauf: Die KI soll den Plan selbst abhaken können und klären, wie Agent, Skills und Integrationen
verbunden sind.

- `SKILL.md`, neuer Unterabschnitt „Wo der Plan liegt“: Die KI schlägt einen Ort vor, an dem sie lesen und schreiben
  kann (Notion, SharePoint, Google Drive), sagt, welchen Zugriff der Mensch geben muss, prüft ihn durch Anlegen,
  Zurücklesen und eine Teständerung und trägt den Link in die Eckdaten ein. Rückfallebene: Plan als Datei. „Ablegen“
  verweist darauf, beim Weitermachen reicht der Link
- `SKILL.md`, neuer Punkt „Verbindungen klären“ in „Die Plattform übersetzen“: ob ein Skill am Agenten angehängt
  werden muss, persönliche und geteilte Skills und ihre Grenzen, Integrationen je Agent, ein Skill lädt einen anderen,
  Chat ohne Agent. Der Ablauf setzte das in 1.5 schon voraus
- Test: beide Teile im `KlickwegTest`, je einmal gebrochen, rot
- Nicht getestet: ein Lauf damit in Langdock

## 26.11.2026 · Projektplan nach dem Testlauf
- Schritte stehen als Tabelle mit Status als Wort („offen“, „erledigt“) und Datum, Ergebnis und Beleg in einer Zeile.
  Die Kästchen „- [ ]“ zeigte Langdock nicht an, der Abschnitt „Erledigt“ entfällt
- „Sofort nachtragen“: Bestätigtes kommt gleich in den Plan, nicht erst beim nächsten Schritt
- „Nicht doppelt fragen“: Was im Plan steht, fragt die KI nicht noch einmal ab, auch nicht im Interview
- Test: Der Plan hat keine Kästchen, und jede Zeile wird nur im Abschnitt „Schritte“ gesucht. Vorher blieb er grün,
  wenn eine Zeile fehlte, weil „| 1.7 “ auch in der Modus-Tabelle steht. Beides einmal gebrochen, rot

## 26.11.2026 · Testlauf des Skills ohne Klickwege in Langdock
Stand 3b24b83 plus debf1d2 als ZIP wie GitHub gebaut und in Langdock importiert (neuer Skill, der alte bleibt
daneben). Testagent nur mit diesem Skill und einer neutralen Anweisung, Modell Sonnet 5.5. Fiktive Abteilung:
Marketing einer erfundenen GmbH, Dateien in SharePoint.

- Belegt: Der Skill springt bei „Richte mit mir unser KI-Betriebssystem ein.“ an und stellt die Startfragen samt Frage
  nach einem Projektplan. Die KI erkennt Langdock selbst, prüft die Konfiguration des Workspaces mit einem eigenen
  Werkzeug, füllt die Übersetzungstabelle für alle acht Bausteine, markiert Unsicheres mit „prüfen“ und lässt sie
  bestätigen. Den Projektplan legt sie als Langdock-Dokument an, mit allen elf Schritten
- Belegt: 1.1 baut sie aus der Vorlage im Unterordner, mit Prüfung. Nach der Meldung „erledigt“ trägt sie Datum, Ergebnis
  und Beleg unter „Erledigt“ ein und nennt den nächsten Schritt
- Belegt: In einem neuen Chat mit dem Plan als Text macht sie richtig bei 1.2 weiter
- Befund (Grenze von Langdock): Das Dokument zeigt „- [ ]“ als normale Liste. Die Kästchen gehen verloren, abgehakt
  ist ein Schritt nur über „Erledigt“
- Befund: Bestätigte Namen und Tabelle trägt sie erst beim nächsten erledigten Schritt in den Plan ein, nicht sofort
- Befund: Das Profil-Interview fragt nach Firma und Abteilung, obwohl sie in den Eckdaten stehen
- Befund: Für 1.1 nennt sie keinen Klickweg, nur „Lege in Langdock einen neuen Agenten an“
- Nicht getestet: echte Schritte auf der Plattform (Agent, Ordner, Schreiben in Excel), die Modi „Einen Baustein“ und
  „Bestehendes Setup prüfen“ mit dem neuen Stand, der normale Chat ohne Agent

## 26.11.2026 · Keine Klickwege: die KI übersetzt, Projektplan
Felix' Vision zu Ende gedacht: Das Repository ist der Blueprint, die KI des Kunden übersetzt ihn auf seine Plattform
und seine angebundenen Systeme. Klickwege veralten in Wochen und stehen deshalb nirgends mehr.

- `plattformen/` gelöscht (Langdock-Seite und Übersicht). Letzter Stand: `git show bd34f00:plattformen/langdock.md`
- `SKILL.md`: neue Abschnitte „Die Plattform übersetzen“ (erschließen, übersetzen, bestätigen lassen) und „Der
  Projektplan“ mit Vorlage. Der Plan hält Eckdaten, Übersetzungstabelle, Schritte zum Abhaken, Erledigtes und Offenes
  fest. Wer später weitermacht, gibt der KI den Plan
- Ablauf: statt „Plattform-Seite“ je Abschnitt die Zeile der Übersetzungstabelle. Schritt 4 klärt alle Zeilen, die
  mit „prüfen“ markiert sind. Der Befund aus Langdock (Schreiben nur in als Tabelle formatierte Bereiche) steht
  plattformneutral beim Technik-Test
- Baustein-Seiten: „Auf deiner Plattform“ nennt die Fragen, die die KI klärt, und die Rückfallebene
- Schritt 0, README, Vorgehen und der Skill kontext-einpflegen ohne Langdock-Klickwege
- Tests: `KlickwegTest` neu, Plattform-Tore entfernt, `LangdockTest` heißt jetzt `VorlagenTest` (nur noch der
  Datumstest). Jedes neue Tor einmal absichtlich gebrochen, alle rot
- Nicht getestet: ein Lauf des umgebauten Skills auf einer Plattform. Offen, ob die KI die Übersetzungstabelle
  zuverlässig selbst erschließt, statt zu raten

## 26.11.2026 · Testlauf des Skills in Langdock
Die ZIP lokal so gebaut wie GitHub und in Langdock als Skill importiert.
- Angenommen: Name, Beschreibung und Anweisungen kommen aus SKILL.md, alle Dateien mit Unterordnern sind im Skill
- Der Agent liest Dateien in Unterordnern (7-pruefer/skill-pruefer.md, die drei Werte richtig genannt)
- Prüf-Modus gegen den Test-Agenten: alle acht Bausteine mit Urteil und Beleg, „nicht prüfbar“ wo nichts zu sehen
  war, drei nächste Schritte mit dem Risiko zuerst, nichts geändert. Kleine Abweichungen: Beleg und Vorschlag in einer
  Spalte, das Profil unter Wissensbasis statt Agent gezählt
- Ohne Nennung des Skills kam auf „Ich will unsere Wissensbasis aufsetzen“ die Startfrage aus dem Skill
- Grenze von Langdock: höchstens 30 hinzugefügte Skills je Person. Im Testkonto erreicht, deshalb über einen Agenten
  getestet; der normale Chat mit @ ist nicht getestet. Hinweis dazu jetzt auf der Langdock-Seite und in Schritt 0
- Gelaufen mit dem Modell „Auto“ des Agenten

## 26.11.2026 · Modus „Bestehendes Setup prüfen“
Felix: Viele haben schon gebaut. Der Skill prüft ein bestehendes Setup gegen den Blueprint.
- SKILL.md: dritter Modus. Die KI lässt sich das Setup zeigen, bewertet je Baustein mit passt, teils, fehlt oder nicht
  prüfbar, braucht für jedes Urteil einen Beleg und schlägt höchstens drei nächste Schritte vor: zuerst Risiken, dann
  Grundlagen, dann der Rest. Maßstab sind „Was immer bleibt“ und die Prinzipien, nicht der Wortlaut der Vorlagen. Sie
  ändert nichts und wechselt danach in den Modus „Einen Baustein“
- Eine Tabelle sagt je Baustein, was die KI sich zeigen lässt
- Beschreibung des Skills, Schritt 0 und README nennen den neuen Modus
- Tests: jeder Baustein in beiden Modus-Tabellen, alle drei Modi in Text und Beschreibung
- Nicht getestet: ein echter Prüf-Lauf gegen einen bestehenden Agenten

## 26.11.2026 · Das Repository ist ein Skill
Felix' Vision: ein robuster Skill, den der Kunde seiner KI gibt. Das ganze Repository ist jetzt dieser Skill im offenen
Format Agent Skills (agentskills.io/specification).
- Neu `SKILL.md` im Hauptordner: wie die KI startet (Startfragen, Plattform, Modus), zwei Modi („Neu aufbauen“,
  „Einen Baustein“ mit Voraussetzung und Abschnitt je Baustein), die Regeln („So führst du“), „Was immer bleibt“, was
  die Plattform können muss und wo was liegt. Name `ki-betriebssystem-ai-first-main`, weil das Format verlangt, dass
  er zum Ordner passt, und die ZIP von GitHub diesen Ordner hat
- Ablauf: Regeln, „Was immer bleibt“ und „Was die Plattform können muss“ stehen jetzt in SKILL.md, der Ablauf enthält
  nur noch die vier Schritte
- Schritt 0: Hauptweg ist jetzt „ZIP als Skill hochladen, im Chat sagen, was du vorhast“. Der bisherige Weg (Dateien
  in einen normalen Chat, Start-Prompt) bleibt als „Ohne Skill-Upload“, jetzt mit SKILL.md als dritter Datei
- Wiedereinstieg in einem neuen Chat: Die KI fragt nach Abteilung, Name des Agenten, Kürzel und letztem Abschnitt
- Neuer Test `SkillTest`
- Nicht getestet: ob Langdock die GitHub-ZIP als Skill annimmt und die Unterordner lesen kann

## 26.11.2026 · Logbuch und Prüfer als Bausteine
Auf Wunsch von Felix: Das System soll vollständig sein. Beide Bausteine sind aus dem internen AI-OS abgeleitet (Skill
system-pruefer und dessen Ablauf-Ende mit dem Logbuch) und plattformneutral beschrieben.
- Neu `6-logbuch/`: Prinzip, Vorlage `vorlage-logbuch.csv` (Datum, Ergebnis, Typ, Skill, Status, Link). Die Regel steht
  in den Anweisungen des Agenten, Abschnitt „Logbuch“, mit Platzhalter für den Link
- Neu `7-pruefer/`: Prinzip und fertiger Skill `skill-pruefer.md`. Der Agent lädt ihn nach jedem Ergebnis (Anweisungen,
  Ausführung Schritt 5), höchstens zwei Runden Nachbessern
- `6-automatisierungen` heißt jetzt `8-automatisierungen`, damit die Automatisierungen am Ende stehen
- Ablauf: neue Abschnitte 1.7 Logbuch und 1.8 Prüfer, „Was immer bleibt“ hat acht Sätze. README, Schritt 0, Vorgehen
  und Schaubild nennen beide Bausteine
- Langdock-Seite: Logbuch bei den Schreibrechten. Neu und in der Oberfläche nachgesehen: „Add table row“ und „Update
  table row“ arbeiten nur in einem Bereich, der in Excel als Tabelle formatiert ist
- Test: Jeder Baustein steht in der README-Übersicht und in Schritt 0
- Nicht getestet: ein echter Lauf mit Logbuch und Prüfer auf Langdock. Offen: ob der Agent den Prüfer zuverlässig von
  selbst lädt

## 25.11.2026 · Erst bauen, dann ins Team. Copilot vorerst heraus
- Das Vorgehen erzählt jetzt dieselbe Reihenfolge wie README und Schritt 0: Erst baust du den Agenten, dann bringst
  du ihn ins Team. Phase 2 heißt „Ausbau mit dem Team“, der eigene erste Skill ist im Workshop das Beispiel
- `plattformen/copilot.md` ist gelöscht: Die Seite war nie durchgespielt und hatte bekannte Lücken. Lieber weniger und
  sauber. Die Spalte „Microsoft Copilot“ in den sechs Baustein-Seiten und in der Übersicht ist mit entfallen. Der letzte
  Stand: `git show c019d70:plattformen/copilot.md`. Die Seite kommt später als eigene, geprüfte Fassung zurück
- Die Kürzungsregel für die Anweisungen (zuerst „Dateien und konkurrierende Skills“, nie Ampel und „Wichtige Regeln“)
  steht jetzt in der Agent-Seite und im Ablauf statt auf der Copilot-Seite
- Tests: Die Tore für Plattform-Seiten gelten für jede Datei im Ordner `plattformen`. Neu:
  `test_copilot_seite_ist_herausgenommen`

## 25.11.2026 · Drei Kanten aus der Konzept-Prüfung
Drei Prüfer haben nur das Konzept geprüft (Prinzipien gegen Vorlagen, Tragfähigkeit ohne Plattform, roter Faden für
Einsteiger). Alle drei: trägt mit Einschränkungen, kein Fund bricht es. Behoben sind drei Stellen:
- „Was fest ist“ stand an drei Stellen verschieden. Jetzt sagt jede Baustein-Seite es unter „Bleiben muss“, die README
  verweist darauf, und der Ablauf trägt dieselben sechs Sätze wortgleich („Was immer bleibt“). Ein Test hält sie gleich
- Der Ablauf nennt zwei Voraussetzungen der Governance: Aktionen abschalten können, eigenes Konto je Person
- Schaubild in der README zeigt jetzt auch die Automatisierungen und sagt, dass „Tools“ kein Baustein ist. Die
  Lernschleife sagt klar: Skills ändert ein Mensch, Wissen schreibt der Agent nach Freigabe
Neu offen, zu klären mit dem Autor der Vorlagen: Wer gibt an einem Haltepunkt frei, der Nutzer oder eine Rolle. Stufe 1
der Automatisierung ist schon Teil des Grundaufbaus. Profil und Governance-Handbuch liegen außerhalb der Lernschleife.
Offen für die Redaktion: erst bauen und dann ins Team (README, Schritt 0) oder Team zuerst (Vorgehen).

## 25.11.2026 · Was das Repository verspricht
Entscheidung nach zwei Prüfrunden, die fast nur Funde zur Bedienung der Plattformen brachten: Fest sind die sechs
Bausteine und ihre Prinzipien. Die Vorlagen sind ein Vorschlag. Die Plattform-Seiten sind eine Hilfe mit Datum, im
Zweifel gilt die Plattform. Das steht jetzt oben auf beiden Plattform-Seiten, in der Übersicht, in der README und in
Regel 4 des Ablaufs. Funde zu Klickwegen gelten damit als Verschleiß, nicht als Mangel. Test: `VersprechenTest`.

Auf Konzept-Ebene offen, zu klären mit dem Autor der Vorlagen: Stufe 2 der Automatisierung gegen „Der Agent ändert
nie selbst einen Skill“. Freigabegrenzen fehlen im Governance-Handbuch. Vertrauliches nur in gelben und roten Skills,
der grüne Pflege-Skill liest aber alle Textdateien. Reihenfolge von Wissen und Skills im Vorgehen und im Ablauf.

## 25.11.2026 · Eigene Umbau-Fehler zurückgenommen
Eine Verlust-Prüfung hat die umgeschriebenen Dateien mit dem Stand vor dem Umbau verglichen. Zurückgenommen ist nur,
was beim Umschreiben schlechter geworden war, alles auf der Langdock-Seite: zwei Doku-Links wieder da, der Hinweis, dass
Knöpfe in der deutschen Oberfläche anders heißen können, wieder da, zwei Aussagen zu OneDrive wieder so vorsichtig wie
vorher („nennt die Doku nicht“ statt „geht nicht“), ein offener Punkt wieder unter „Noch offen“. Die übrigen Funde
dieser Runde sind bewusst nicht behoben.

## 24.11.2026 · Widersprüche und Lücken nach der zweiten Prüfung
Vier unabhängige Prüfer (Verweise, Widersprüche, je ein Durchlauf als KI für Langdock und Copilot).
- Widersprüche behoben: Der Index-Prompt ging von einem leeren Index aus. „Aktiv“ hatte zwei Bedingungen. „Drei Werte“
  bei vier Stellen. „Bleiben muss“ ohne das Kürzel. Zwei Regeln der KI widersprachen dem eigenen Ablauf. Zwei Verweise
  auf die Copilot-Seite zeigten ins Leere. Die Anweisungs-Vorlage hat leer 8.000 Zeichen, nicht 8.001
- Langdock-Lücken geschlossen: Der Technik-Test hat jetzt Vorbereitung und ein Beispiel für die Eingabe. Die Seite
  nennt die Excel-Aktionen für die drei Tabellen und wer in der Ablage Bearbeitungsrecht braucht. Schritt 2 sagt, dass
  Dateien und Integrationen vor dem Test da sein müssen. Neu auf der Seite, in der Oberfläche nachgesehen: Name, Teilen,
  Chat mit dem Agenten, Skill bearbeiten
- Copilot ist auf der Seite, in Schritt 0 und in der Übersicht als nicht durchgespielt gekennzeichnet, mit den
  bekannten Lücken. Behoben sind dort nur die falschen Angaben
- Nicht entschieden, weil es Inhalt der Vorlagen ist: Stufe 2 der Automatisierung gegen „Der Agent ändert nie selbst
  einen Skill“. Freigabegrenzen und Freigabestelle fehlen im Governance-Handbuch. Die Spalte „Grenze“ im Tab Orte ist
  nirgends erklärt. Der Wert „täglich live“ in kontext-pflege ist nirgends definiert. Besitzer als Name oder als Rolle
- Neuer Test `WiderspruchTest`

## 24.11.2026 · Der Ablauf gehört der KI
- `ablauf-fuer-die-ki.md` neu geschrieben: Er spricht jetzt die KI an, nicht mehr den Menschen. Vorne stehen ihre Regeln
  („So führst du“), jeder Abschnitt nennt Ziel, Datei, Vorgehen, Prüfung und den Abschnitt der Plattform-Seite. Die
  Nummern 1.1 bis 1.6 und Schritt 2 bis 4 sind geblieben, damit alle Verweise halten
- Der Start-Prompt in Schritt 0 ist kurz: fünf Grundregeln und der Verweis auf den Ablauf
- Der Ablauf nennt keine Plattform mehr beim Namen. Die Plattform-Seiten haben dieselben Abschnitte in derselben
  Reihenfolge („Vorher klären (Admin)“, Agent, Integrationen, Governance, Skills, Wissensbasis, Testen …)
- Inhaltlich berichtigt: Im kontext-log stehen zwei Beispielzeilen, im Index keine. Die Ergänzung für Notizen gilt nur,
  wenn die Abteilung Notizen zu Kunden oder Fällen führt. Die Wissensbasis darf nach den ersten Skills kommen, wie
  Schritt 0 es verspricht
- Neu im Ablauf, aus den Testläufen in Langdock: Fragen offen stellen statt mit erfundener Auswahl, Screenshot oder
  kopierte Antwort reichen als Prüfung, und wie man eine Datei als `.md` speichert, steht bei den Regeln statt erst in
  Schritt 3
- Neuer Test `AblaufTest`
- Kurzlauf in Langdock mit Sonnet 5.5 nach dem Umbau: Start mit dem kurzen Prompt, Admin-Punkte, Wiedereinstieg bei
  1.4 und Anlegen des Feedback-Skills. Die KI stellte die Startfragen als Klartext, forderte Vorlagen mit Ordner und
  Dateiname an, nannte den Weg „Plugins“ › „Erstellen“ › „Skill“ und setzte `[OFFEN: Name]` statt zu erfinden. Nicht
  gelaufen: 1.1 bis 1.3 mit dem neuen Ablauf, 1.6, Schritt 2 bis 4, das Modell „Auto“, Copilot

## 24.11.2026 · Schlanker nach dem Audit
Drei unabhängige Prüfer haben das Repository gelesen (Laie, Redakteur, Architekt). Umgesetzt sind Fehler, Arbeitsspuren
und Doppelungen; der Ablauf für die KI ist noch nicht neu geschrieben.
- Vier Fehler behoben: toter Verweis auf „04-Prompts“ in der Skill-Vorlage, Satz ohne Ziel im Feedback-Skill, „Bleiben
  muss“ im Start-Prompt ausgeschrieben, Widerspruch zu „Replace file“ geklärt (in Langdock am 24.11.2026 nachgesehen:
  Google Drive hat die Aktion, SharePoint nicht)
- Arbeitsspuren aus dem Nutzertext: Testbericht in Schritt 0, Prüfvermerke auf der Langdock-Seite und im Ablauf. Dieses
  Changelog liegt jetzt unter `.github` und ist nicht mehr im Download
- Plattform-Seiten neu geschnitten: keine eigene Schrittliste mehr, jede Angabe einmal je Baustein, offene Punkte
  gesammelt unter „Noch offen“. Langdock nennt die Aktionen von Google Drive und SharePoint so, wie sie in der
  Oberfläche heißen. Auf der Copilot-Seite entfallen der Punkt „Zweiter Agent zum Prüfen“ (verwies auf eine
  Prüf-Anleitung, die es nicht mehr gibt) und der Hinweis auf IT und Betriebsrat beim Feedback-Log
- Vorgehen: die wortgleiche Kopie zur Wissensbasis aus dem Ablauf durch einen Verweis ersetzt, die eigene Zählung
  „Schritt 1 bis 8“ entfernt, Kursreste gestrichen
- Neuer Test `SchnittTest`; der Download-Test prüft jetzt den vorgemerkten Stand statt HEAD

## 24.11.2026 · Nach dem Testlauf in Langdock
- Klickweg für Skills in Langdock berichtigt: „Plugins“ › „Erstellen“ › „Skill“, angehängt wird im Agenten unter
  „Skills“ › „Skill hinzufügen“. Vorher stand ein Weg über die Seitenleiste „Skills“, den es dort nicht gibt
- Schritt 0 empfiehlt für den Aufbau das stärkste freigeschaltete Modell; die Langdock-Seite sagt, wo man es umstellt
  (Knopf „Auto“)
- Feedback-Skill: festes Datum im Kopf durch die Stelle `[✏️ Datum]` ersetzt
- Drei neue Tests halten das fest (`LangdockTest`)

## 24.11.2026 · Schritt 0
- `0-START-HIER.md` ist der einzige Einstieg: was du brauchst, zwei Dateien hochladen, Start-Prompt abschicken, der KI
  folgen, ins Team bringen. Der Start-Prompt steht direkt dort; `START-PROMPT.md` entfällt
- `ANLEITUNG.md` heißt jetzt `ablauf-fuer-die-ki.md`, damit der Name sagt, für wen die Datei ist
- README und Plattform-Seiten beschreiben den Start nicht mehr selbst, sondern verweisen auf Schritt 0. Ein Test hält das fest

## 24.11.2026 · Ein roter Faden
- Sechs Bausteine, sechs Fragen: Jede Baustein-Seite hat denselben Aufbau (Prinzip, Vorlage, Plattform, was du anders
  machen kannst). Das Prinzip ist fest, die Vorlage ein Vorschlag
- Dateinamen zeigen die Rolle: `vorlage-`, `prompt-`, `skill-`. Die Sammeldatei der Anpass-Prompts ist auf die Bausteine
  verteilt
- Eine Anleitung (`ANLEITUNG.md`) statt vier Dateien; zum Start lädt man nur sie und die Seite der Plattform hoch
- Schaubilder als Mermaid im Text statt Folien-Bilder
- Nur noch Langdock und Microsoft Copilot; Beispiel-Wissensordner, Nachrüsten und Konzept-Seite entfernt
- Neues Tor `test_struktur.py`: gleicher Aufbau je Baustein, Rollen-Namen, jede Datei verlinkt, Prompt enthält seine
  Vorlage wortgleich

## 24.11.2026 · Aus Sicht von Einsteigern überarbeitet
- README beginnt mit „Los geht's“: entpacken, fünf Dateien in einen normalen Chat laden, Start-Prompt einfügen (ZIP im
  Chat ist nur bei ChatGPT belegt)
- Start-Prompt liest die Seite der Plattform, schlägt Klickwege in der offiziellen Doku nach (in Langdock über „Platform
  Help“), richtet Integrationen und Lernschleife mit ein und kürzt Texte nach der Regel der Plattform
- Lernschleife als eigener Baustein (`5-lernschleife/`) mit Kreislauf, zwei Spuren, sechs Hebeln und Rhythmus
- Je Plattform „Einrichten Schritt für Schritt“ mit Integrationen und Rechten, „Was hier nicht geht“ und eine Übersicht
  „Was geht wo“; neu recherchiert mit Doku-Links
- Copilot: Kürzungsregel für die Grenze von 8.000 Zeichen
- Material nur für Menschen (Konzept, Vorgehen, Bilder, Beispiel-Wissensordner, Nachrüsten) liegt in `docs/`

## 24.11.2026 · Neu aufgebaut nach Bausteinen
- Gliederung nach den Bausteinen Agent, Skills, Wissensbasis, Governance und Automatisierungen, je Baustein ein Ordner mit
  kurzer Erklärung und Vorlagen
- Vorlagen, Anleitung, Prompts, Start-Prompt und Muster-Wissensordner aus dem DepartmentOS-Kurs übernommen
- Je Plattform (Langdock, Claude, ChatGPT, Microsoft Copilot) eine Seite, wie jeder Baustein dort angebunden wird
- Vorgehen in drei Phasen mit Rollen, Skills-Workshop und Lernschleife
- Die frühere Fassung (eigenes Konzept, eigene Vorlagen, Einrichtungs-Skill mit Interview) liegt in der git-Historie bis
  Commit 66a0f4a
