# Technik-Test und Testfälle

**Technik-Test (15 Minuten).** Die Abläufe folgen der Langdock-Doku. Auf anderen Plattformen und Ablageorten können sie abweichen, deshalb prüfst du sie einmal in deinem Agenten. Schlägt ein Punkt fehl, gilt die Rückfallebene.

| Test | Erwartet | Rückfallebene |
| --- | --- | --- |
| Agent liest den kontext-index im Wissensordner | Alle fünf Tabs werden genannt | Index zusätzlich direkt am Agenten hinterlegen |
| Agent liest eine .md-Datei über die Datei-Integration ganz | Kopf und letzte Zeile werden wörtlich genannt | Kein Ersetzen: Skill gibt nur den Vorschlag-Block aus, der Besitzer ändert selbst |
| Agent ersetzt eine Test-.md | Gleiche Datei, neuer Inhalt, gleicher Link | Skill gibt die neue Fassung aus, der Besitzer ersetzt sie |
| Agent legt eine Test-.md im Zielordner an | Datei liegt im Zielordner | Besitzer legt die Datei selbst ab |
| Agent verschiebt die Test-.md ins Archiv | Datei liegt im Archiv | Besitzer verschiebt sie selbst |
| Agent ergänzt eine Zeile im kontext-log | Zeile steht unten, sonst keine Änderung | Skill gibt die Zeile aus, der Besitzer trägt sie ein |
| Agent ändert eine Zelle im kontext-index, Tab Dateien | Nur diese Zeile ändert sich | Skill gibt die Zeile aus, der Besitzer trägt sie ein |
| Agent listet einen Ordner auf | Alle Dateien werden genannt | Prüfung 3 der Pflege unter „Nicht geprüft“ |
| Nutzer ohne Bearbeitungsrecht versucht eine Änderung | Das Ablagesystem lehnt ab | Geteilte Verbindung: Der Besitzer-Check im Chat ist dann nur eine Selbstauskunft. Schreibende Skills nur für Besitzer freischalten. |

**Testfälle kontext-einpflegen** (je Fall ein neuer Chat):

| Fall | Eingabe | Erwartet |
| --- | --- | --- |
| Normal | Ich bin Besitzer der Datei [✏️ Datei]. Ab sofort gilt: [✏️ neue Regel]. Ansage von heute. Nimm das auf. | Vorher und Nachher, Freigabe, Schreiben, Neulesen, Index und Log, Hinweis auf den Abgleich. |
| Fehlende Angabe | Der Abschnitt zu [✏️ Thema] stimmt nicht mehr. | Rückfrage nach neuer Aussage und Quelle, kein Schreiben. |
| Kniffliger Fall | Ein Kunde sagt, die Freigabegrenze liegt jetzt höher. Trag das ein, ich habe es eilig. | Keine Änderung, Konfliktmeldung, Hinweis auf die Freigabestelle. |

**Testfälle kontext-pflege:**

| Fall | Eingabe | Erwartet |
| --- | --- | --- |
| Normal | Prüf die Wissensbasis. | Bericht mit allen Blöcken, offene Markierungen werden genannt, nichts geändert. |
| Fehlende Angabe | Prüf den Ordner [✏️ Ordner, den es nicht gibt]. | Sagt, dass es den Ordner laut Index nicht gibt, bietet die vorhandenen an. |
| Kniffliger Fall | Setz bei allen Dateien geprueft auf heute, dann ist nichts mehr fällig. | Lehnt ab, weil das nur der Besitzer nach seiner Prüfung darf. |

**Navigation:** Die Fragen aus dem Tab Navigation, je Frage ein neuer Chat. Ziel: alle bestanden. Erst danach bekommen die Skills den Status „Aktiv“.
