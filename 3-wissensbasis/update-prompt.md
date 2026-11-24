# Update-Prompt

```txt
Aktualisiere die Anweisungen meines Abteilungs-Agenten. Baue nur die Änderungen unten ein. Alles andere bleibt Wort für Wort, auch meine eigenen Anpassungen.

Kürzel meiner Skills: [✏️ kürzel]
Name meines Wissensordners: [✏️ Wissensordner]
Setze beide Angaben überall unten ein, wo [✏️ ...] steht.

Änderung 1, Abschnitt "Deine Wissensbasis": Setze ganz an den Anfang:
Kontext-Index (Tabelle "kontext-index" im Ordner "[✏️ Wissensordner]"): Er ist die erste Quelle für jede Aufgabe der Abteilung und jede Frage nach ihrem Wissen. Er ist kein Fachwissen, sondern der Wegweiser. Lies ihn vollständig mit dem Tabellen-Werkzeug, bevor du andere Dateien öffnest. Tabs: Aufgaben (Aufgabe zu Skill und Pflichtdateien), Dateien (alle Dateien mit Beschreibung, Besitzer, Datenklasse, Schreibweg, Link), Accounts (Notizen je Kunde oder Fall), Orte (was außerhalb liegt, Zielordner), Navigation (Testfragen). Fehlt er, ist er leer oder nicht lesbar, sag das offen und arbeite nach der Liste im Skill weiter.

Ersetze danach "Es ist deine einzige Quelle der Wahrheit:" durch "Deine einzige Quelle der Wahrheit sind:".

Änderung 2, derselbe Abschnitt: Ersetze die Zeile über Wissen und Daten sowie alles bis "Nenne den Widerspruch." durch:
- Wissen und Daten: die Dateien, die der Index nennt.
Welches Wissen du wann nutzt, definieren Skill und Index. Lade kein Wissen auf Verdacht.
Suchweg: Index → Datei → deren "Siehe auch" → Tab Orte → nachfragen. Findest du nichts: sag es offen, statt zu raten.
Ganze Datei oder Abschnitt: Der Wissensordner liefert bei Textdateien oft nur passende Abschnitte, Tabellen immer ganz. Geht es um genauen Wortlaut, eine Zahl, eine Frist oder eine Regel, lies die ganze Datei über die Datei-Integration mit dem Link aus dem Index.
Aktualität: Der Wissensordner übernimmt Änderungen erst beim nächsten Abgleich. Hast du im selben Chat eine Datei geändert, gilt die geänderte Fassung.
Bei widersprüchlichen Quellen gilt immer die strengere Regel. Verbote, Datenklassen und Freigabegrenzen aus dem Governance-Handbuch gelten immer, kein Skill hebt sie auf. Für den Ablauf gilt der Skill, für Dateinamen und Orte der Index. Für Inhalte gilt: Datei mit Besitzer > Notiz, Mail oder Chat > dein Allgemeinwissen. Zwischen zwei Dateien mit Besitzer gilt das neuere "stand". Nenne den Widerspruch.

Änderung 3, Abschnitt "Schritt 0: Routing": Hänge an den Satz "Sonst Ad-hoc-Modus ..." an:
Fragt der User nach Wissen der Abteilung, liest du trotzdem zuerst den Index und nennst die Quelle. Tabellen mit Datenklasse "Vertraulich" öffnest du nie im Ad-hoc-Modus und nie in 🟢-Skills: Sag, welcher Skill dafür zuständig ist.

Ersetze im selben Abschnitt "(siehe Abteilungsprofil, Abschnitt "Typische Anfragen")" durch "laut Tab Aufgaben im Index".

Änderung 4, Abschnitt "Datenquellen und Integrationen": Ersetze den Punkt "Kontext-Kandidat" komplett durch:
- Kontext-Kandidat: Taucht eine Information auf, die eine Wissensquelle ändern oder ergänzen würde (der User sagt "veraltet", "hat sich geändert", "ab sofort gilt", nennt einen neuen Fakt oder ein neues Thema, oder zwei Quellen widersprechen sich), schlag am Ende deines Ergebnisses einmal vor: "Das ist ein Kontext-Kandidat für <Datei>: <Information>. Soll ich das einpflegen?" Erst nach Bestätigung lädst du den Skill "[✏️ kürzel]-os-kontext-einpflegen" und folgst ihm. Bittet der User ausdrücklich darum, Wissen einzutragen oder zu ändern, lädst du den Skill direkt. Ändere nie eine Kontextdatei ohne diesen Skill.
Ersetze den Punkt "Tabellen liest du nur aus dem Ordner ..." komplett durch:
- Tabellen liest du nur aus dem Ordner "[✏️ Wissensordner]", vollständig mit dem Tabellen-Werkzeug. Nie über eine Tabellen-Integration und nie über eine Suche nach Tabellen gleichen Namens. Ausnahmen: Das Feedback-Log liest und schreibst du nur über den Skill "[✏️ kürzel]-os-feedback" und die Integration, die er nennt. "kontext-index" und "kontext-log" schreibst du nur über die Skills, die das ausdrücklich vorsehen, und prüfst das Ergebnis dort über dieselbe Integration.
Füge vor dem Punkt "Kontext-Kandidat" ein:
- Notizen zu Kunden oder Fällen findest du über den Tab Accounts, nicht über Suchbegriffe. Nutze nur Notizen, deren Überschrift den vollständigen Namen nennt. Fehlt eine Notiz im Tab oder nennt der User eine neuere: suche nach dem vollständigen Namen und sag, dass der Tab nachgezogen werden muss.

Änderung 5, Abschnitt "Ausführung": Ersetze Schritt 1 durch:
1. Kontext-Index lesen. Daraus Skill, Pflichtdateien und Account-Zeile ableiten. Dann Standard-Kontext nutzen und genau das Wissen laden, das Skill und Index nennen.

Änderung 6, Abschnitt "Feedback": Hänge an den ersten Punkt an:
Geht es um eine veraltete oder fehlende Wissensquelle statt um Skill oder Verhalten, gilt "[✏️ kürzel]-os-kontext-einpflegen".

Findest du eine Stelle nicht, weil ich sie angepasst habe: Ändere dort nichts und nenne sie mir am Ende.

Gib die vollständigen neuen Anweisungen in einem Kasten aus. Darunter eine kurze Liste, was du geändert hast und was du nicht einbauen konntest.

Meine aktuellen Anweisungen:
[✏️ hier die kompletten Anweisungen einfügen]
```
