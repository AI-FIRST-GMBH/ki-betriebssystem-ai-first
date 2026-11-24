# KI-Betriebssystem in Langdock einrichten

Das sind die Schritte 1 bis 4 aus der [Startseite zum Einrichten](README.md), genau für Langdock. Was im Gespräch wichtig
ist, wie Pausen gehen und was am Ende kommt, steht dort.

Die Knöpfe unten heißen so in der deutschen Oberfläche von Langdock. Ist dein Langdock auf Englisch eingestellt, heißen sie
anders.

## Schritt 1: Datei herunterladen
1. Klick auf diesen Link: **[ki-betriebssystem-ai-first-main.zip](https://github.com/AI-FIRST-GMBH/ki-betriebssystem-ai-first/archive/refs/heads/main.zip)**.
   Das ist das ganze KI-Betriebssystem als eine Datei. Darin steckt der Skill „betriebssystem-einrichten“ mit allem, was er
   braucht. Der Link geht nur, wenn du bei GitHub angemeldet bist und Zugang zum Repository hast.
2. Öffne deinen Ordner „Downloads“. Dort liegt jetzt die Datei „ki-betriebssystem-ai-first-main.zip“.
3. **Mach die Datei nicht auf.** Langdock braucht sie genau so, wie sie ist.

Liegt in „Downloads“ statt der Datei ein Ordner „ki-betriebssystem-ai-first-main“? Das macht Safari auf dem Mac von selbst. Dann:
1. Klick oben in der Leiste auf „Safari“ und dann auf „Einstellungen …“.
2. Klick auf „Allgemein“.
3. Nimm den Haken bei „„Sichere“ Dateien nach dem Download öffnen“ heraus.
4. Lade die Datei noch einmal herunter.

## Schritt 2: Datei in Langdock hochladen
1. Öffne Langdock im Browser.
2. Klick links in der Leiste auf **Plugins**.
3. Klick rechts oben auf den schwarzen Knopf **Erstellen**.
4. Klick auf **Skill**.
5. Klick auf **skill hochladen**.
6. Klick in das Feld zum Auswählen. Es öffnet sich ein Fenster mit deinen Dateien.
7. Klick in diesem Fenster auf „Downloads“ und dann doppelt auf „ki-betriebssystem-ai-first-main.zip“.
8. Es öffnet sich ein Fenster „Skill konfigurieren“. Unter „DATEIEN“ steht eine lange Liste mit Ordnern wie „1-konzept“ und
   „4-vorlagen“. Steht dort nur „SKILL.md“, ist es die falsche Datei: Klick auf **Zurück** und nimm „ki-betriebssystem-ai-first-main.zip“.
9. Klick auf **Importieren**.

Rechts oben steht dann kurz „Skill erfolgreich importiert.“ Der Skill heißt „betriebssystem-einrichten“.

Klappt das Hochladen nicht:
- Die richtige Datei heißt „ki-betriebssystem-ai-first-main.zip“.
- Hast du die Datei aus Versehen geöffnet, lade sie noch einmal herunter (Schritt 1).

**Lade die Datei nur einmal hoch.** Langdock zeigt jede hochgeladene Fassung unter demselben Namen, und man erwischt später
leicht eine alte. Willst du eine neuere Fassung hochladen (zum Beispiel, weil es einen neuen Stand gibt), lösch zuerst die
alte: **Plugins** › auf „betriebssystem-einrichten“ klicken › oben **…** › **Löschen**. Hing die alte schon an deinem
Agenten, häng danach die neue an (Schritt 3, Punkte 8 bis 10) und klick rechts oben auf **Aktualisieren**.

Siehst du links kein „Plugins“ oder später kein „Agenten“? Dann ist es für dich abgeschaltet. Frag die Person, die
Langdock bei euch verwaltet.

## Schritt 3: Den Assistenten anlegen
In Langdock heißt ein Assistent „Agent“. Er bekommt eine feste Anweisung und den Skill aus Schritt 2.

> **Nimm für den Agenten ein starkes Modell.** Die Einrichtung ist ein langes Gespräch mit vielen Schritten. Dafür braucht
> der Agent eines der stärksten Modelle, ein sogenanntes Frontier-Modell. Wir empfehlen **Claude Opus 5.5** oder ein
> ähnlich starkes Modell. Kleinere, schnelle Modelle überspringen eher Schritte oder Fragen. Stell das Modell am Agenten
> ein, bevor du auf **Erstellen** klickst. Steht Opus 5.5 bei euch nicht zur Auswahl, nimm das stärkste Modell in der Liste
> oder frag die Person, die Langdock bei euch verwaltet.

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
   Ziel: Ein Grundgerüst aus Wissensbasis, Kern-Anweisung, Sperren, erstem Bereich, erstem Skill und Lernschleife.
   Vorgehen: Nutze dafür den Skill „betriebssystem-einrichten“ und seine Dateien.
   Grenzen: Nichts senden, löschen oder teilen. Keine echten Kunden- oder Personendaten.
   Form: Deutsch, Du-Form, kurze Schritte.
   ```
7. Klick in Langdock in das große Feld **Anweisungen** und füg den Text ein (Strg + V, auf dem Mac Cmd + V).
8. Weiter unten steht die Zeile **Skills**. Klick dort auf **Skill hinzufügen**.
9. Tipp „betriebssystem“ in das Suchfeld.
10. Klick auf „betriebssystem-einrichten“. Der Skill steht jetzt in der Zeile „Skills“.
11. In der Zeile **Integrationen** klickst du nichts an. Integrationen sind Verbindungen zu Mail, Kalender oder Ablage. Für
    die Einrichtung braucht der Assistent sie nicht.
12. Klick rechts oben auf den schwarzen Knopf **Erstellen**. Danach steht dort „Agent verwenden“.

Alles andere auf der Seite lässt du, wie es ist (außer dem Modell, siehe den Hinweis oben). Klick nicht auf „Teilen“: Der Agent ist erst einmal nur für dich.

Steht „betriebssystem-einrichten“ bei Punkt 10 mehrmals in der Liste, hast du mehrere Fassungen hochgeladen, und du siehst
nicht, welche die neueste ist. Dann lösch alle Fassungen (so wie in Schritt 2 unter „Lade die Datei nur einmal hoch“
beschrieben), lade die Datei einmal neu hoch und mach hier mit Punkt 8 weiter.

## Schritt 4: Mit dem Assistenten sprechen
1. Klick rechts oben auf **Agent verwenden**. Der Chat öffnet sich in einem neuen Tab (oben im Browser erscheint ein
   weiterer Reiter).
2. Schreib: **Richte unser KI-Betriebssystem ein.**
3. Nach höchstens einer Minute antwortet er. Er sagt, dass ihr Langdock in diesem Agenten nutzt und dass er mit deinem Konto
   arbeitet. Er zeigt die Programme, die er darüber erreicht, und fragt, welche davon das Team mit ihm nutzen soll. Dann hat
   alles geklappt.
4. Fehlt in der Liste etwas oder ist sie leer, schreib ihm, welche Programme das Team nutzt. Zum Beispiel: „Wir nutzen
   Outlook, Teams und SharePoint.“
5. Beantworte danach seine Fragen in ganz normalen Sätzen.

Antwortet er ganz allgemein und fragt nicht nach euren Programmen, fehlt der Skill. Mach dann Schritt 3 ab Punkt 8 noch
einmal und klick danach rechts oben auf **Aktualisieren**.

**Deinen Agenten wiederfinden:** Klick links in der Leiste auf **Agenten**, dann oben auf den Reiter **Von mir erstellt**.
Klick auf „KI-Betriebssystem einrichten“. Es öffnet sich ein kleines Fenster. Klick dort auf **Chat starten**.

**Antwort-Knöpfe:** Zeigt er Knöpfe statt einer Frage im Text, klick einen davon an. So lange steht über seiner Antwort
„Arbeitet seit …“. Das ist normal, er wartet nur auf deinen Klick.

Wie es im Gespräch weitergeht, mit Schaltern, Pausen und der Übersicht am Ende: [Startseite zum Einrichten](README.md).
