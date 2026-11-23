# KI-Betriebssystem in Langdock einrichten

Diese Anleitung ist für dich, wenn deine Firma Langdock nutzt. Du brauchst keine Technik-Kenntnisse.

**Worum es geht:** Ein KI-Betriebssystem ist eine Sammlung kurzer Texte. Sie sagen der KI, wie eure Firma arbeitet, was
sie weiß und was die KI darf und was nicht.

**So läuft es ab:** Du lädst eine Datei herunter, gibst sie Langdock und legst einen Assistenten an. Der Assistent stellt dir
dann Fragen zu deiner Firma, eine nach der anderen. Am Ende hast du alle Texte für euer KI-Betriebssystem.

**Dauer:** 10 Minuten zum Vorbereiten, dann 1 bis 2 Stunden im Gespräch. Du kannst zwischendurch Pause machen.

**Bevor du anfängst:**
- Du brauchst einen Zugang zu Langdock in deiner Firma.
- Nimm am Anfang nur erfundene Beispiele, keine echten Namen von Kunden oder Kollegen. Echte Daten kommen erst dazu,
  wenn eure Datenschutz-Fachleute zugestimmt haben. Der Assistent erinnert dich daran.
- Die Knöpfe unten heißen so in der deutschen Oberfläche von Langdock. Ist dein Langdock auf Englisch eingestellt, heißen
  sie anders.

## Schritt 1: Datei herunterladen
1. Klick auf diesen Link: **[einrichtung-langdock.zip](https://github.com/AI-FIRST-GMBH/ki-betriebssystem-ai-first/raw/main/0-start-hier/einrichtung-langdock.zip)**.
2. Öffne deinen Ordner „Downloads“. Dort liegt jetzt die Datei „einrichtung-langdock.zip“.
3. **Mach die Datei nicht auf.** Langdock braucht sie genau so, wie sie ist.

Liegt in „Downloads“ statt der Datei ein Ordner „einrichtung-langdock“? Das macht Safari auf dem Mac von selbst. Dann:
1. Klick oben in der Leiste auf „Safari“ und dann auf „Einstellungen …“.
2. Klick auf „Allgemein“.
3. Nimm den Haken bei „„Sichere“ Dateien nach dem Download öffnen“ heraus.
4. Lade die Datei noch einmal herunter.

## Schritt 2: Datei in Langdock hochladen
Die Datei ist ein „Skill“. Ein Skill ist eine Anleitung, die der Assistent befolgt. Diese hier führt durch die Einrichtung.

1. Öffne Langdock im Browser.
2. Klick links in der Leiste auf **Plugins**.
3. Klick rechts oben auf den schwarzen Knopf **Erstellen**.
4. Klick auf **Skill**.
5. Klick auf **skill hochladen**.
6. Klick in das Feld zum Auswählen. Es öffnet sich ein Fenster mit deinen Dateien.
7. Klick in diesem Fenster auf „Downloads“ und dann doppelt auf „einrichtung-langdock.zip“.
8. Es öffnet sich ein Fenster „Skill konfigurieren“. Unter „DATEIEN“ steht eine lange Liste mit Ordnern wie „1-konzept“ und
   „4-vorlagen“. Steht dort nur „SKILL.md“, ist es die falsche Datei: Klick auf **Zurück** und nimm „einrichtung-langdock.zip“.
9. Klick auf **Importieren**.

Rechts oben steht dann kurz „Skill erfolgreich importiert.“ Der Skill heißt „betriebssystem-einrichten“.

Klappt das Hochladen nicht, hast du die falsche Datei erwischt:
- Die richtige Datei heißt genau „einrichtung-langdock.zip“ und ist etwa 90 KB groß.
- Erscheint oben kurz eine englische Meldung mit „Blocked file type“, hast du das ganze Paket genommen statt der einen Datei
  (eine größere Datei, deren Name auf „main“ endet). Lade die richtige Datei über den Link in Schritt 1.
- Hast du die Datei aus Versehen geöffnet, lade sie noch einmal herunter (Schritt 1).

**Lade die Datei nur einmal hoch.** Langdock zeigt jede hochgeladene Fassung unter demselben Namen, und man erwischt später
leicht eine alte. Willst du eine neuere Fassung hochladen (zum Beispiel, weil es einen neuen Stand gibt), lösch zuerst die
alte: **Plugins** › auf „betriebssystem-einrichten“ klicken › oben **…** › **Löschen**. Hing die alte schon an deinem
Agenten, häng danach die neue an (Schritt 3, Punkte 8 bis 10) und klick rechts oben auf **Aktualisieren**.

Siehst du links kein „Plugins“ oder später kein „Agenten“? Dann ist es für dich abgeschaltet. Frag die Person, die
Langdock bei euch verwaltet.

## Schritt 3: Den Assistenten anlegen
In Langdock heißt ein Assistent „Agent“. Er bekommt eine feste Anweisung und den Skill aus Schritt 2.

1. Klick links in der Leiste auf **Agenten**.
2. Klick oben auf den schwarzen Knopf **Agenten erstellen**.
3. Es öffnet sich eine Seite „Neuen Agent erstellen“. Schreib dort nichts, sondern klick rechts oben auf **Zum Editor**.
4. Ist dein Fenster breit, ist die Seite jetzt zweigeteilt. Links ist ein Chatfeld „Beschreibe, was er tun soll“. Dort
   schreibst du nichts. Alles Folgende machst du im Teil mit dem Feld „Anweisungen“.
5. Über dem Feld „Anweisungen“ steht in grauer Schrift „Unbenannter Agent“. Klick darauf und tipp als Namen:
   **KI-Betriebssystem einrichten**
6. Fahr mit der Maus über den grauen Kasten hier unten. Rechts oben im Kasten erscheint ein Kopier-Zeichen (zwei kleine
   Rechtecke). Klick darauf. Damit kopierst du diesen Text:
   ```
   Rolle: Du hilfst einer KI-Verantwortlichen, in ihrer Firma ein KI-Betriebssystem aufzubauen.
   Ziel: Ein Grundgerüst aus Kern-Anweisung, persönlicher Anweisung, Regeln, Wissensbasis, erstem Skill und Lernschleife.
   Vorgehen: Nutze dafür den Skill „betriebssystem-einrichten“ und seine Dateien.
   Grenzen: Nichts senden, löschen oder teilen. Keine echten Kunden- oder Personendaten.
   Form: Deutsch, Du-Form, kurze Schritte.
   ```
7. Klick in Langdock in das große Feld **Anweisungen** und füg den Text ein (Strg + V, auf dem Mac Cmd + V).
8. Weiter unten steht die Zeile **Skills**. Klick dort auf **Skill hinzufügen**.
9. Tipp „betriebssystem“ in das Suchfeld.
10. Klick auf „betriebssystem-einrichten“. Der Skill steht jetzt in der Zeile „Skills“.

Steht „betriebssystem-einrichten“ in der Liste mehrmals, hast du mehrere Fassungen hochgeladen, und du siehst nicht, welche
die neueste ist. Dann lösch alle Fassungen (so wie in Schritt 2 unter „Lade die Datei nur einmal hoch“ beschrieben), lade
die Datei einmal neu hoch und mach hier mit Punkt 8 weiter.
11. In der Zeile **Integrationen** klickst du nichts an. Integrationen sind Verbindungen zu Mail, Kalender oder Ablage. Für
    die Einrichtung braucht der Assistent sie nicht.
12. Klick rechts oben auf den schwarzen Knopf **Erstellen**. Danach steht dort „Agent verwenden“.

Alles andere auf der Seite lässt du, wie es ist. Klick nicht auf „Teilen“: Der Agent ist erst einmal nur für dich.

## Schritt 4: Mit dem Assistenten sprechen
1. Klick rechts oben auf **Agent verwenden**. Der Chat öffnet sich in einem neuen Tab (oben im Browser erscheint ein
   weiterer Reiter).
2. Schreib: **Richte unser KI-Betriebssystem ein.**
3. Nach höchstens einer Minute antwortet er. Er sagt, dass ihr Langdock nutzt, zeigt eine Liste eurer Programme und
   fragt, ob sie vollständig ist. Dann hat alles geklappt.
4. Fehlt in der Liste etwas oder ist sie leer, schreib ihm, welche Programme ihr nutzt. Zum Beispiel: „Wir nutzen Outlook,
   Teams und SharePoint.“
5. Beantworte danach seine Fragen in ganz normalen Sätzen.

Antwortet er ganz allgemein und fragt nicht nach euren Programmen, fehlt der Skill. Mach dann Schritt 3 ab Punkt 8 noch
einmal und klick danach rechts oben auf **Aktualisieren**.

**Deinen Agenten wiederfinden:** Klick links in der Leiste auf **Agenten**, dann oben auf den Reiter **Von mir erstellt**.
Klick auf „KI-Betriebssystem einrichten“. Es öffnet sich ein kleines Fenster. Klick dort auf **Chat starten**.

Gut zu wissen:
- **Er fragt eine Sache nach der anderen.** Weißt du etwas nicht, schreib „weiß ich nicht“. Er merkt sich den Punkt als
  offen und macht weiter.
- **Er schlägt Texte vor.** Passt einer, schreib „passt“. Sonst sag ihm, was anders sein soll.
- **Eine Antwort kann bis zu einer Minute dauern.** Das ist normal.
- **Siehst du einen Vorschlag nicht,** schreib: „Zeig mir das bitte als normale Nachricht.“
- **Zeigt er Antwort-Knöpfe** statt einer Frage im Text, klick einen davon an. So lange steht über seiner Antwort
  „Arbeitet seit …“. Das ist normal, er wartet nur auf deinen Klick.

## Unterwegs: Schalter und Pausen
**Schalter umlegen.** Bei Schritt 4 von 10 gibt dir der Assistent eine Liste, was in Langdock abgeschaltet werden muss.
Damit kann die KI später nie selbst Mails verschicken oder Dateien löschen. Die meisten Schalter darf nur umlegen, wer
Langdock in eurer Firma verwaltet (der Admin). Bist du das nicht, schick ihm die Liste und lass dir danach ein
Bildschirmfoto der Einstellungen schicken. Getestet werden die Schalter nur mit den harmlosen Proben, die der Assistent
nennt, nie mit echtem Senden oder Löschen. Füg das Bild in den Chat ein und schreib: „Die Schalter sind umgelegt.“ Erst dann
geht es weiter. Der Assistent wartet an dieser Stelle auf dich. Macht er trotzdem gleich mit der nächsten Frage weiter,
schreib: „Halt, erst die Schalter.“ Braucht der Admin länger, mach hier eine Pause (siehe unten).

**Pause.** Zweimal bietet dir der Assistent eine Pause an. Du kannst aber jederzeit aufhören:
1. Schreib: „Gib mir eine Übersicht zum Weitermachen.“
2. Kopier diese Übersicht und alle Texte, die er dir bisher gegeben hat, in ein Dokument.
3. Später öffnest du einen neuen Chat mit demselben Agenten (siehe „Deinen Agenten wiederfinden“ oben).
4. Schreib „Weiter mit der Einrichtung“.
5. Füg darunter die Übersicht und die schon fertigen Texte ein, mindestens die Kern-Anweisung (den Grundtext für die KI,
   den er dir früh im Gespräch gibt). Ein neuer Chat kennt das alte Gespräch nicht. Er macht dann dort weiter, wo du
   aufgehört hast.

## Am Ende
Der Assistent zeigt dir eine Übersicht:
- was erledigt ist (✅),
- was noch offen ist und wer es klärt (❌),
- welcher Text wohin gehört.

Kopier dir die Übersicht und alle Texte in ein Dokument. Die Texte sind Vorschläge. Eure Geschäftsführung gibt sie frei,
bevor das Team damit arbeitet. Wie es danach weitergeht, steht in der
[Beschreibung des ganzen Wegs](../VORGEHEN.md) ab Schritt 5.
