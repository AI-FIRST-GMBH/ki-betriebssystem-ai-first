# 6. Lernschleife: wie das System besser wird

## Was ist die Lernschleife?
Alle Wege, auf denen das System besser wird. Der Agent selbst lernt nicht dazu. **Besser werden die Dateien, die er liest:**
die Wissensbasis und die Skills. Eine Korrektur, die nur in einem Chat passiert, ist im nächsten wieder weg. Kommt sie als
Änderung zurück ins System, profitieren alle, und derselbe Fehler passiert nicht noch einmal.

## Drei Wege
1. **Neues Wissen kommt hinein:** Besitzer sagen „Pflege das ein …“, alle anderen „Fürs Wiki: …“.
2. **Bestehendes Wissen bleibt aktuell:** Jede Änderung zeigt, welche anderen Dateien betroffen sind; eine wöchentliche
   Pflege prüft die ganze Wissensbasis ([../4-vorlagen/lernschleife/wissen-pflegen.md](../4-vorlagen/lernschleife/wissen-pflegen.md)).
3. **Skills werden besser:** Korrekturen werden eingeordnet und, wenn sie immer gelten sollen, zur Regel im Skill.
Darüber liegt der **OS-Check**: wöchentlich prüfen, ob das Ganze funktioniert.

## Korrekturen einordnen
Korrigiert jemand ein Ergebnis, ordnet der Agent jede Änderung ein:
- **einmalig:** gilt nur hier (im Zweifel einmalig),
- **Wissen:** ein neuer Fakt für alle, Vorschlag mit Datei und Quelle,
- **Regel:** wäre beim nächsten Mal sicher wieder nötig, Vorschlag mit Ort, Wortlaut und Prüffall.
Dann fragt er einmal: „Ja / nein / einmalig je Nummer?“ Übernommen wird erst nach Ja, durch den Besitzer.
Vorlage: [../4-vorlagen/lernschleife/korrekturen-einordnen.md](../4-vorlagen/lernschleife/korrekturen-einordnen.md).

Damit man Korrekturen später auswerten kann, wird das **KI-Original aufgehoben**: Entwürfe werden an Ort und Stelle
bearbeitet, das Original bleibt als Kommentar oder erste Version erhalten. So entstehen Korrektur-Paare.

## Das Logbuch
Nach jeder Aufgabe ein kurzer Eintrag: was, wann, welcher Skill, Link. Ohne Inhalte und ohne Namen. Das Logbuch ist ein
Index, keine Aufgabenliste. Ausgewertet wird je Skill, nie je Person.
Vorlage: [../4-vorlagen/lernschleife/logbuch.md](../4-vorlagen/lernschleife/logbuch.md).

## Wochen-Auswertung
Einmal pro Woche sammelt der Agent die Korrektur-Paare und sucht Muster. Ein Vorschlag entsteht erst ab **drei gleichen
Fällen**, höchstens drei Vorschläge pro Woche. Rückfälle (eine Regel steht schon da, der Fehler kommt trotzdem) meldet er ab
dem ersten Fall. Sinnvoll ab etwa dem zweiten Monat.
Vorlage: [../4-vorlagen/lernschleife/wochen-auswertung.md](../4-vorlagen/lernschleife/wochen-auswertung.md).

## Messen
Mit eingefrorenen **Mess-Fällen** prüft ihr zwei Dinge:
- **Auffindbarkeit:** Findet der Agent zu einer Alltagsfrage die richtige Datei, mit wenigen Dateien außerhalb des Startkontexts?
- **Skill-Wahl:** Nimmt er bei einer Bitte den richtigen Skill?
Ziel: 9 von 10. Messt vor und nach jedem größeren Umbau.
Vorlage: [../4-vorlagen/lernschleife/mess-faelle.md](../4-vorlagen/lernschleife/mess-faelle.md).

## OS-Check
Ein wöchentlicher Check mit fünf Blöcken: Technik, Automatisierungen, Auffindbarkeit, Nutzung, Abweichung von der echten
Arbeit. Jede Bewertung mit Beleg. Am Ende höchstens drei Probleme, ein Rückbau-Vorschlag (was weg kann) und ein
Übernahme-Vorschlag (was der Agent als Nächstes übernehmen könnte).
Vorlage: [../4-vorlagen/lernschleife/os-check.md](../4-vorlagen/lernschleife/os-check.md).

## Zeitplan
| Ab wann | Was |
| --- | --- |
| Woche 1 | Korrekturen einordnen, Logbuch |
| Woche 2 | OS-Check von Hand, wöchentlich |
| Monat 2 | Wochen-Auswertung der Korrekturen |
| Monat 3 | OS-Check als Automatisierung |

Zurück zum [Überblick](README.md) · Begriffe: [begriffe.md](begriffe.md)
