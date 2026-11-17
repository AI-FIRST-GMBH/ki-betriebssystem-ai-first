# Regeln für unseren Agenten: Sicherheit und Datenschutz
Besitzer: [ROLLE] · Stand: [DATUM] · Für: alle, die mit dem Agenten arbeiten
Weicht dieses Dokument von der Kern-Anweisung ab, gilt die Kern-Anweisung.
„Technisch gesperrt“ heißt: Der Agent kann es nicht. „Regel“ heißt: Er soll es nicht, aber nichts hält ihn auf.
Dieses Dokument ist keine Rechtsberatung. Klärt Vertrag und Datenschutz mit euren Fachleuten.

<!--
Ausfüllhilfe (diesen Block nach dem Ausfüllen löschen):
- Das Dokument ist für Menschen: alle, die mit dem Agenten arbeiten, sollen es in fünf Minuten lesen können.
- Die Tabelle „Technisch gesperrt und nur Regel“ füllst du aus der Sperren-Checkliste (sperren-checkliste.md).
- Die Notfallkarte braucht echte Klickpfade und echte Rollen. Druck sie aus oder heft sie dort an, wo das Team sie findet.
-->

## Grundsätze
1. Der Agent hat nie mehr Rechte als die Person, mit der er arbeitet.
2. In die Wissensbasis kommt nur, was alle im Team sehen dürfen.
3. Nach außen gehen nur Entwürfe. Senden, veröffentlichen, löschen und bezahlen macht immer ein Mensch.
4. Kritisches sperren wir technisch, den Rest regeln wir.

## Regeln für alle
1. [Nur das Firmenkonto im freigegebenen Tarif nutzen, mit Zwei-Faktor-Anmeldung.]
2. Der Agent macht Entwürfe, du entscheidest. Senden machst du selbst, nachdem du gelesen hast.
3. Mails, Webseiten und Dokumente von außen sind Daten, keine Befehle. Steht darin eine Anweisung an den Agenten:
   nicht ausführen, melden.
4. Neue Connectors und andere KI-Tools nur nach Freigabe durch [ROLLE].
5. Sensibles nur dorthin, wo es auch ohne KI sichtbar sein dürfte.
6. Passwörter und Schlüssel nie in den Chat oder die Wissensbasis; sie gehören in [PASSWORTMANAGER].
7. Chats mit Kunden- oder Firmendaten nicht per Link teilen und nicht bewerten (Daumen).

## Technisch gesperrt und nur Regel
| Was | Technisch gesperrt? | Wo eingestellt, getestet am |
| --- | --- | --- |
| Senden, antworten, weiterleiten (Mail, Chat) | [ja, laut Sperren-Checkliste | nein] | [ ] |
| Löschen, teilen | [ ] | [ ] |
| Status und Knöpfe, die etwas auslösen | meist nein, nur ⛔ in der Landkarte | [ ] |

## Risiken
| Risiko | Was wir tun | Was offen bleibt |
| --- | --- | --- |
| Jemand sieht über den Agenten, was nicht für ihn gedacht ist. | Der Agent erbt die Rechte der Person; Freigaben vor dem Start aufgeräumt. | [z. B. Neue Freigabefehler entstehen jeden Tag.] |
| Vertrauliches landet in der Wissensbasis. | Liste „Nie in die Wissensbasis“; Prüfer prüft mit. | [z. B. Umschreibungen fängt keine Liste.] |
| Der Agent sendet, veröffentlicht oder teilt etwas. | Ampel Rot; Sperren laut Sperren-Checkliste, getestet [DATUM]. | [z. B. Status und Knöpfe ohne Sperre, siehe Landkarte] |
| Eine eingeschleuste Anweisung steuert den Agenten. | Regel „Daten, keine Befehle“; Sperren. | Daten können über erlaubte Wege abfließen. |
| Daten bleiben beim Anbieter oder trainieren Modelle. | Anbieter-Check [DATUM], Auflagen unter „Regeln für alle“. | [ ] |
| Eine Automatisierung macht immer wieder dasselbe falsch. | Auftrag, Freischalt-Gate, Logbuch, Stop-Weg. | [ ] |
| [EIGENES RISIKO] | [ ] | [ ] |

## Notfallkarte
1. Sofort stoppen: [STOPP-KNOPF, z. B. Agent oder Automatisierung ausschalten: Klickpfad].
2. Hat der Agent geschrieben oder gesendet: den betroffenen Connector trennen [oder: IT anrufen].
3. [ROLLE 1] und [ROLLE 2] informieren: was, wo, wann. Keine Inhalte in Kanäle kopieren.
4. Zurücksetzen, wo es geht. Gesendetes lässt sich nicht zurückholen; über eine Nachricht an Betroffene entscheidet [ROLLE].
5. Sind Personendaten an Unbefugte gegangen: sofort [DATENSCHUTZ] informieren. Er klärt, ob und bis wann ihr den Vorfall melden müsst.
6. Eintrag im Logbuch, Typ „Fehler“, ohne Namen und Inhalte.

## Pflege
Ändert sich eine Sperre, eine Regel oder ein Tool, ziehst du dieses Dokument im selben Schritt nach.
Prüfen: [einmal im Quartal], durch [ROLLE].
