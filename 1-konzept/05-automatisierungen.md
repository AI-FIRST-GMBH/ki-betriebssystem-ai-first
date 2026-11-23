# 5. Automatisierungen: was von selbst läuft

## Was ist eine Automatisierung?
Eine Aufgabe, die der Agent ohne Bitte erledigt, nach Zeitplan oder bei einem Ereignis. Sie ist **derselbe Skill mit einem
anderen Auslöser**. Sie liefert nur Entwürfe, Vorschläge oder Einträge, nie etwas Gesendetes.

## Erst im Chat, dann automatisch
Eine Automatisierung wiederholt auch jeden Fehler, nur schneller und ohne dass jemand hinschaut. Automatisiert wird deshalb
nur ein Skill, der im Chat schon langweilig zuverlässig ist: alle Prüffälle bestanden, mehrere echte Läufe ohne
Korrektur. Prüffragen vorher:
1. Hat der Skill alle Prüffälle bestanden?
2. Kommt die Aufgabe oft genug, dass sich das lohnt?
3. Ist klar, wo das Ergebnis landet und woran man „erledigt“ erkennt?
4. Reicht ein Entwurf, oder müsste etwas gesendet werden? (Senden geht nicht.)
5. Lassen sich alle Werkzeuge, die die Automatisierung nicht braucht, im Tool sperren?
6. Gibt es einen Stop-Weg, den jemand kennt?

## Zeitplan oder Ereignis
Der Zeitplan ist der Normalfall. Ein Ereignis als Auslöser (z. B. „bei jeder neuen Mail“) ist ein neues Recht, das die
Geschäftsführung freigibt, weil es den Agenten auf Inhalte von außen reagieren lässt.

## Der Auftrag
Je Automatisierung gibt es eine Datei, den **Auftrag**. Er legt fest: Zweck, Skill, Auslöser, unter welchem Konto sie läuft,
welche Quellen sie liest, welche Tools sie mit welchen Rechten nutzt, was gesperrt ist, wo das Ergebnis landet, was sie nie
darf, woran sie Neues und Erledigtes erkennt, wie sie ihren Lauf nachweist, wann sie meldet, was bei Fehlern passiert und
wie man sie stoppt. Der Prompt im Tool ist dann nur ein Satz: „Lies den Auftrag X und führe ihn aus.“
Vorlage: [../4-vorlagen/automatisierungen/auftrag-vorlage.md](../4-vorlagen/automatisierungen/auftrag-vorlage.md).

## Das Freischalt-Gate
Eingeschaltet wird erst nach sechs Stationen, jede mit Beleg:
1. **Testlauf**, von Hand gestartet und beobachtet,
2. **Gegenprobe der Sperren** ohne Aufruf: Die gesperrten Werkzeuge fehlen in der Werkzeugliste, dazu ein Bildschirmfoto
   der Einstellung,
3. **Prüfer** hat das Ergebnis bestanden,
4. **Fehler und Stop-Weg** ausprobiert,
5. **Bewährung**, z. B. zwei Wochen mit wenig Nacharbeit,
6. **Freigabe** durch die Geschäftsführung.
Vorlage: [../4-vorlagen/automatisierungen/freischalt-gate.md](../4-vorlagen/automatisierungen/freischalt-gate.md).

## Wenn die Automatisierung fragt
Manche Automatisierungen brauchen eine Entscheidung. Dann fragt sie in einem festen Kanal, mit nummerierten Fragen, bei
denen Option a die Empfehlung ist, und versteht kurze Antworten wie „ok“ oder „1a 2b“. Was sie nach welcher Antwort tun
darf, steht abschließend im **Freigabe-Katalog**. Rot bleibt rot: Auf „ok, schick ab“ antwortet sie nur mit dem Link zum
Entwurf. Vorlagen: [Freigabe-Katalog](../4-vorlagen/automatisierungen/freigabe-katalog.md),
[Meldungen](../4-vorlagen/automatisierungen/meldungen.md).

## Betriebsregeln
- Eine Sache, eine Automatisierung.
- Feste Zeitfenster für Fragen an Menschen; Meldungen bündeln.
- Je Lauf ein Eintrag im Logbuch, auch wenn es nichts zu tun gab. So sieht man, ob sie läuft.
- Eine Übersicht aller Automatisierungen mit Takt: [../4-vorlagen/automatisierungen/takt.md](../4-vorlagen/automatisierungen/takt.md).

## Gute erste Automatisierungen
1. **Wissen einsammeln:** „Fürs Wiki“-Meldungen und neue Quellen sammeln und dem Besitzer vorlegen. Am besten zuerst.
   Ausgefülltes Beispiel: [../5-beispiel/automatisierungen/wissen-einsammeln.md](../5-beispiel/automatisierungen/wissen-einsammeln.md).
2. **Mail-Entwürfe** für wiederkehrende Anfragen.
3. **Nachbereitung von Kundenterminen:** Notiz und nächster Schritt als Entwurf.
4. **OS-Check:** wöchentlich prüfen, ob das System funktioniert (erst von Hand, nach etwa drei Monaten automatisch).

Wo Automatisierungen in deinem Tool angelegt werden: [../2-werkzeuge/](../2-werkzeuge/).

Weiter: [6. Lernschleife](06-lernschleife.md)
