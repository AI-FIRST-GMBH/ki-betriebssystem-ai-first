# Der ganze Weg: vom Download bis das Team damit arbeitet

Ein KI-Betriebssystem ist eine Sammlung kurzer Texte. Sie sagen der KI, wie eure Firma arbeitet, was sie weiß und was sie
darf und was nicht. Diese Seite zeigt dir, wie ihr es aufbaut, in sieben Schritten. Du brauchst keine Technik-Kenntnisse.

**Die sieben Schritte auf einen Blick**
1. Vorab klären: Darf eure Firma das KI-Tool mit echten Daten nutzen?
2. Den Einrichtungs-Assistenten vorbereiten.
3. Das Einrichtungs-Gespräch führen. Der Assistent fragt, du antwortest.
4. Gefährliche Funktionen im KI-Tool abschalten lassen.
5. Die Geschäftsführung gibt die Texte frei.
6. Die Texte einbauen und mit zwei, drei Kollegen starten.
7. Laufen lassen und Woche für Woche verbessern.

**Wer mitmacht**
- **Du:** die Person, die das KI-Betriebssystem bei euch aufbaut und betreut.
- **Admin:** die Person, die euer KI-Tool verwaltet und dort Einstellungen ändern darf. Bei Claude heißt sie „Owner“.
- **Geschäftsführung:** gibt die Regeln frei, also was die KI darf und was nicht.
- **Verantwortliche der Bereiche** (zum Beispiel Vertrieb oder Service): geben das Wissen und die Anleitungen ihres
  Bereichs frei.

Fachwörter sind beim ersten Mal erklärt. Alle auf einen Blick: [Begriffe](1-konzept/begriffe.md).

## Schritt 1: Vorab klären
**Wer:** du, zusammen mit Geschäftsführung und Datenschutz.

1. Öffne die Seite zu eurem Tool: [Claude](2-werkzeuge/claude.md), [ChatGPT](2-werkzeuge/chatgpt.md),
   [Langdock](2-werkzeuge/langdock.md) oder [Microsoft Copilot](2-werkzeuge/copilot.md). Wir nennen sie unten „deine
   Tool-Seite“.
2. Lies dort ganz oben „Tarif“ bzw. „Lizenz“ und den Abschnitt „Datenschutz und Datenort“. Ihr braucht einen Firmentarif
   mit Vertrag zur Auftragsverarbeitung (ein Datenschutz-Vertrag mit dem Anbieter), und eure Daten dürfen nicht zum
   Trainieren der KI genutzt werden.
3. Füll den [Anbieter-Check](4-vorlagen/regeln/anbieter-check.md) aus. Das ist ein Fragebogen zum Anbieter, zum Beispiel
   wo eure Daten liegen und wie lange sie gespeichert werden. Der Assistent fragt im Gespräch nicht danach; das klärst du
   hier.
4. Gib den Anbieter-Check eurem Datenschutz und dem Betriebsrat, sobald alle Fragen beantwortet sind. Die Einrichtung muss
   darauf nicht warten, sie läuft bis dahin mit erfundenen Beispielen.

Arbeitet ihr nicht im Chat eines KI-Tools, sondern mit einer KI, die direkt mit Dateien arbeitet (zum Beispiel Claude Code),
in einem Repository (ein Ordner, der jede Änderung festhält, zum Beispiel auf GitHub; nur für Technik-Teams)? Dann nimm als
Tool-Seite den [Weg mit einem Repository](2-werkzeuge/repository.md) und prüf Tarif und Datenschutz für beide: die KI und den
Dienst, auf dem der Ordner liegt.

**Fertig, wenn:** der Anbieter-Check ein Ergebnis hat („freigegeben“ oder „freigegeben mit Auflagen“) und eure
Datenschutz-Fachleute es bestätigt haben. **Bis dahin nutzt du in allen Schritten nur erfundene Beispiele.**

## Schritt 2: Den Einrichtungs-Assistenten vorbereiten
**Wer:** du. Bei manchen Tools hilft der Admin.

Die Einrichtung macht ein Assistent in eurem KI-Tool. Er bekommt dafür eine Anleitung, den „Einrichtungs-Skill“. Ein
Skill ist eine Anleitung, die die KI befolgt.

1. Mach die Schritte 1 bis 3 auf der Seite für dein Tool. Welche es gibt, steht auf der Startseite
   [KI-Betriebssystem einrichten](0-start-hier/README.md). Dann weiter mit Schritt 3 auf dieser Seite.
2. **Steht dort für dein Tool noch „folgt“?** Mach, was auf deiner Tool-Seite im Abschnitt „Einrichtungs-Skill
   bereitstellen“ steht. Beim Weg mit einem Repository liegt der Skill schon im heruntergeladenen Ordner (Zeile „Skills“
   auf der Seite).
3. Lade den Ordner „_pruef-faelle“ nicht mit hoch. Darin stehen Testaufgaben mit den richtigen Antworten. Sähe der
   Assistent sie, wären die Tests wertlos.
4. Stell den Skill erst nur für dich bereit, wo dein Tool das kann. Gilt in deinem Tool alles sofort für alle (das ist bei
   Skills so, die der Owner in Claude bereitstellt), sag es dem Team vorher.

**Fertig, wenn:** der Assistent auf den Satz „Richte unser KI-Betriebssystem ein“ dein Tool und den Arbeitsort nennt, die
Programme zeigt, die er über dein Konto erreicht, und fragt, welche davon das Team mit ihm nutzen soll.

## Schritt 3: Das Einrichtungs-Gespräch führen
**Wer:** du. In der Mitte kommt kurz der Admin dazu. Für deine Antworten musst du die Firma kennen, nicht die Technik.

1. Schreib dem Assistenten: „Richte unser KI-Betriebssystem ein.“
2. Beantworte seine Fragen. Er geht zehn Schritte durch: wo ihr arbeitet und welche Programme der Agent nutzt, eure Firma,
   euer Firmenwissen, den Grundtext für die KI, eine Liste der Schalter für den Admin, den ersten Bereich, die erste Aufgabe
   für die KI, deine persönlichen Wünsche (nur wo sie in eurem Tool wirken), das Lernen aus Korrekturen und eine Übersicht
   am Ende. Nach Verantwortlichen, Freigaben oder Datenschutz fragt er nicht; das klärt ihr in den Schritten 1, 4 und 5
   auf dieser Seite.
3. Kopier jeden Text, den er dir gibt, in ein Dokument.
4. **Bei Punkt 5 von 10 gibt er dir die Liste der Schalter** für den Admin (Schritt 4 auf dieser Seite). Das Gespräch geht
   weiter. Bis die Schalter stehen, verbindet ihr keine Programme, die schreiben oder senden können.
5. Tipps fürs Gespräch, Pausen und das Weitermachen in einem neuen Chat stehen auf der Startseite
   [KI-Betriebssystem einrichten](0-start-hier/README.md), Abschnitte „Im Gespräch“ und „Unterwegs“.

Drei Texte aus dem Gespräch kommen auf dieser Seite noch öfter vor:
- **Kern-Anweisung:** der Grundtext, den die KI bei jeder Aufgabe liest. Darin steht, wer ihr seid, wie ihr schreibt und
  was die KI darf.
- **Persönliche Anweisung:** deine persönlichen Wünsche an die KI, zum Beispiel deine Rolle und deine Ziele.
- **Erste Aufgabe:** eine Aufgabe, die jede Woche vorkommt, als Skill mit Testaufgaben. Eine Aufgabe, die von selbst läuft,
  plant der Assistent erst, wenn diese Testaufgaben bestanden sind, und auch dann nur als Plan.

Plan ein bis zwei Stunden ein (so im Test mit Langdock).

**Fertig, wenn:** der Assistent dir die Übersicht am Ende gezeigt hat. Darin steht je Schritt, was erledigt ist (✅, mit
Beleg aus dem Gespräch), was offen ist und wer es klärt (❌), und welcher Text wohin gehört.

## Schritt 4: Gefährliche Funktionen abschalten
**Wer:** der Admin, sobald du ihm die Liste aus dem Gespräch gegeben hast (Punkt 5 von 10).

Die KI soll nie selbst Mails verschicken, Dateien löschen oder etwas veröffentlichen. Das regelt nicht nur ein Text,
sondern ein Schalter im Tool. Bis diese Schalter stehen, darf die KI in euren Programmen nur lesen, und ihr hängt keine
weiteren Verbindungen und Skills an.

1. Gib dem Admin die [Sperren-Checkliste](4-vorlagen/regeln/sperren-checkliste.md), die der Assistent für euch ausgefüllt
   hat. Darin steht, was in eurem Tool abgeschaltet werden muss.
2. Der Admin schaltet alles ab, was sendet, löscht, teilt, einlädt, veröffentlicht oder bezahlt. Wo diese Schalter sind,
   steht auf deiner Tool-Seite im Abschnitt „Was du abschalten musst“.
3. Der Admin macht von den Einstellungen jedes verbundenen Programms ein Bildschirmfoto.
4. Testet die Schalter nur mit den harmlosen Proben aus Teil 4 der Checkliste. **Nie mit echtem Senden, Löschen oder
   Teilen.**

**Fertig, wenn:** es für jedes verbundene Programm ein Bildschirmfoto gibt und die harmlosen Proben bestanden sind.

## Schritt 5: Freigabe holen
**Wer:** die Geschäftsführung. Du legst ihr die Texte vor.

1. Leg der Geschäftsführung diese Texte vor:
   - die Kern-Anweisung,
   - die Ampel: was die KI selbst darf (grün), vorher fragt (gelb) und nie tut (rot),
   - die Grenzen in der Landkarte. Die Landkarte ist eine Liste, wo eure Daten liegen und was die KI dort nie tun darf,
   - die Sperren-Checkliste aus Schritt 4,
   - die [Freigabe-Regeln](4-vorlagen/regeln/freigabe-regeln.md): wer welche Änderung am System freigibt.
2. Leg die Texte des ersten Bereichs der oder dem Verantwortlichen dieses Bereichs vor. Erst nach der Freigabe trägt diese
   Person das Prüfdatum in die Texte ein.

Am Anfang ändert die KI nichts selbst. Sie schlägt Änderungen nur vor, und die Verantwortlichen der Bereiche übernehmen sie.

**Fertig, wenn:** die Freigabe der Geschäftsführung schriftlich vorliegt.

## Schritt 6: Einbauen und mit wenigen Kollegen starten
**Wer:** du. Die Kern-Anweisung trägt ein, wer das Tool verwaltet oder den Assistenten bearbeiten darf.

**Die Texte einbauen.** Wohin jeder Text gehört, steht in der Übersicht aus Schritt 3 und auf deiner Tool-Seite im
Abschnitt „Wo kommt was hin?“. Geh in dieser Reihenfolge vor:
1. Trag die Kern-Anweisung ein. Bei manchen Tools gehören das Inhaltsverzeichnis des Wissens und die Landkarte mit hinein.
2. Leg das Firmenwissen ab: Inhaltsverzeichnis, Landkarte und die Texte des ersten Bereichs.
3. Stell die Skills bereit, darunter den „Prüfer“: eine Anleitung, mit der eine zweite KI Ergebnisse gegenprüft. Eine
   Verbindung zu Mail, Ablage oder anderen Programmen hängst du nur an, wenn ihre Schalter aus Schritt 4 stehen.
4. Leg die Testaufgaben an einen Ort, den die KI nicht als Wissen hat.
5. Leg das Logbuch an: eine eigene Liste, in der die KI festhält, was sie getan hat. Es gehört nicht zum Firmenwissen. Die
   KI darf dort nur neue Einträge anlegen, nichts ändern und nichts löschen. Ob und wie das geht, steht auf deiner
   Tool-Seite in der Zeile „Logbuch“.
6. Sobald eure ausgefüllten Texte liegen, nimm den Einrichtungs-Skill wieder vom Assistenten ab und aus dem Wissen der KI
   alles heraus, was du für die Einrichtung heruntergeladen hast (die Ordner „1-konzept“, „2-werkzeuge“, „3-skills“ und
   „4-vorlagen“). Sonst findet die KI die leere Vorlage statt eures echten Texts. Die Skills, die du in Punkt 3
   bereitgestellt hast, bleiben.

**Starten.**
1. Öffne einen neuen Chat und stell eine der Testfragen zum ersten Bereich, die der Assistent dir in Schritt 3 gegeben
   hat. Die KI muss den richtigen Text als Quelle nennen.
2. Füll die Vorlage [Mess-Fälle](4-vorlagen/lernschleife/mess-faelle.md) mit 10 bis 20 Fragen aus, so wie sie im Team
   gestellt werden: mindestens eine je Bereich, eine zur Landkarte und eine, deren Antwort absichtlich fehlt. Sie prüfen, ob
   die KI den richtigen Text findet und die richtige Anleitung wählt. Leg die Datei zu den Testaufgaben.
3. Lass die Fragen mit den Texten zum Einfügen aus der Vorlage laufen („Messprompt“), jeweils in einem neuen Chat ohne
   Gedächtnis. Gedächtnis heißt: Die KI merkt sich Dinge aus früheren Chats. Wo du es ausschaltest, steht auf deiner
   Tool-Seite.
4. Trag die Ergebnisse in die Tabelle „Ergebnisse“ der Vorlage ein. Das ist euer Ausgangswert. Später misst du mit denselben
   Fragen noch einmal und siehst, ob es besser geworden ist.
5. Gib die KI mit ihren Skills zuerst nur zwei, drei Kollegen. Wirkt eine Einstellung in deinem Tool sofort für alle (das
   ist bei der Anweisung für alle in Claude so), sag es dem ganzen Team vorher.
6. Wo die persönliche Anweisung in eurem Tool wirkt, richtet jede dieser Personen ihre ein. Dafür schreibt sie dem
   Einrichtungs-Assistenten: „Richte unser KI-Betriebssystem ein. Ich bin eine einzelne Person im Team, für die schon alles
   steht.“ Dann fragt er nur nach ihren persönlichen Wünschen und zeigt am Ende eine Übersicht.
7. Wirkt die persönliche Anweisung in eurem gemeinsamen Assistenten nicht, schau auf deiner Tool-Seite in die Zeile
   „Persönliche Anweisung“. Dort steht, was stattdessen gilt.

**Fertig, wenn:** die KI die Testfrage mit der richtigen Quelle beantwortet, der Ausgangswert aufgeschrieben ist und die
Kollegen mit echter Arbeit anfangen.

## Schritt 7: Laufen lassen und verbessern
**Wer:** alle, die mitmachen. Die wöchentlichen Prüfungen stößt du an.

- **Korrekturen:** Korrigier Ergebnisse der KI direkt im Chat. Sie ordnet dann jede Änderung ein: Gilt sie nur dieses eine Mal, fehlt
  Wissen, oder braucht es eine neue Regel? Wie das abläuft: [Korrekturen einordnen](4-vorlagen/lernschleife/korrekturen-einordnen.md).
- **Neues Wissen:** Schreib der KI „Fürs Wiki: …“ oder „Pflege das ein: …“ („Wiki“ meint euer Firmenwissen). Dann nimmt
  sie es mit dem Skill [Wissen einpflegen](3-skills/wissen-einpflegen/SKILL.md) auf. Einen weiteren Bereich füllst du mit
  dem Skill [Bereich-Interview](3-skills/bereich-interview/SKILL.md), eine weitere Aufgabe mit dem Skill
  [Skill bauen](3-skills/skill-bauen/SKILL.md).
- **Jede Woche, erst von Hand:** Prüf mit der [Wissens-Pflege](4-vorlagen/lernschleife/wissen-pflegen.md), ob das Wissen
  stimmt und gefunden wird. Ab der zweiten Woche prüfst du zusätzlich mit dem [OS-Check](4-vorlagen/lernschleife/os-check.md)
  (OS steht für Betriebssystem), ob das System selbst noch funktioniert.
- **Aufgaben, die von selbst laufen:** erst, wenn eine Aufgabe im Chat zuverlässig klappt. Dann schreibst du einen
  [Auftrag](4-vorlagen/automatisierungen/auftrag-vorlage.md): was die Aufgabe tut, wann sie läuft und was sie nie darf.
  Bevor sie eingeschaltet wird, braucht sie einen Testlauf, eine Probezeit und die Freigabe der Geschäftsführung
  ([Freischalt-Prüfung](4-vorlagen/automatisierungen/freischalt-gate.md)). Jede solche Aufgabe steht mit einer Zeile in der
  [Liste aller Aufgaben, die von selbst laufen](4-vorlagen/automatisierungen/takt.md), auch wenn sie ausgeschaltet ist.
- **Weitere Kollegen dazunehmen:** Pass im Anbieter-Check Frage 6 an („Wer im Team bekommt das Tool?“) und lass es die
  Geschäftsführung freigeben. Dann teilst du die KI mit ihnen, und sie richten ihre persönliche Anweisung ein wie in
  Schritt 6.

**Fertig:** nie ganz. Das System wird besser, weil die Texte besser werden, nicht die KI.
