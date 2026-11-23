---
name: bereich-interview
description: "Bringt einen Bereich (z. B. Vertrieb, Service, Firma) per Interview in die Wissensbasis. Liest erst den Bestand und die Quellen, fragt dann nur nach Lücken, Widersprüchen und Faustregeln, schlägt eine Themenliste vor und schreibt nach Freigabe drei bis fünf Kontext-Dateien mit Quellen, dazu Index-Zeilen und Testfragen. Beim zweiten Lauf nur Lücken und Fälliges. Verwenden, wenn der Besitzer eines Bereichs sagt „Bring meinen Bereich ins Wissen“, „Frag mich zu meinem Bereich aus“, „Was weiß das System über Vertrieb und was fehlt?“. Einzelne Ansage oder ein Dokument: wissen-einpflegen; ganze Einrichtung: betriebssystem-einrichten."
metadata:
  besitzer: "[ROLLE, z. B. KI-Verantwortliche]"
  stand: "[DATUM]"
  wissen: "kontext/index.md, kontext/landkarte.md, kontext/firma/thema-vorlage.md, regeln/nie-in-die-wissensbasis.md"
  tools: "Ablage: Quellen lesen · Wissensbasis: Dateien als Entwurf schreiben"
  ampel: "Grün: lesen, Vorschläge, Entwürfe der Dateien · Gelb: Dateien in die Wissensbasis übernehmen (nur nach Ja des Besitzers) · Rot: Kunden- oder Personendaten aufnehmen"
  messwert: "Zahl der Fragen bis zur freigegebenen Themenliste; Anteil der Testfragen, die der Agent danach mit der richtigen Datei beantwortet"
---
<!--
Ausfüllhilfe (diesen Block nach dem Anpassen löschen): Ersetze in metadata [ROLLE] und [DATUM]. Den Rest kannst du so
lassen. Ändere Schritte nur, wenn eure Abläufe anders sind, und halte dann die Prüffälle in pruef-faelle/ nach.
-->
# Bereich per Interview ins Wissen bringen

Die Person ist Besitzer eines Bereichs und weiß viel, was nirgends aufgeschrieben ist. Du schreibst, sie entscheidet, was
gilt. Gut ist das Ergebnis, wenn der Agent danach Alltagsfragen aus dem Bereich mit der richtigen Datei beantwortet und
nichts darin erfunden ist.

## Ergebnis
- Drei bis fünf Kontext-Dateien nach `kontext/firma/thema-vorlage.md`, als Text zum Übernehmen
- die neuen Zeilen für den Bereichs-Index und den Haupt-Index, neue Orte für die Landkarte
- je Datei eine Testfrage, wie sie im Alltag gestellt würde, mit der Datei, die die Antwort enthält

## Schritte
1. **Erst lesen**, weil du nur nach dem fragen sollst, was die Quellen nicht sagen: Index, Landkarte, die Dateien im Bereich
   und die Quellen, die die Person nennt (Handbuch, Vorlagen, Ordner, Links). Nur lesen, nichts ändern.
2. **Stand zeigen** in höchstens fünf Zeilen: welche Dateien es gibt, was als [OFFEN] oder [WIDERSPRUCH] markiert ist, was
   in den Quellen steht. Gibt es den Bereich schon, kümmere dich nur um Lücken, Widersprüche und fällige Dateien.
3. **Interview.** Frag nur nach Lücken, Widersprüchen zwischen Quellen, Abläufen, Entscheidungen und Faustregeln
   („Woran erkennst du …?“).
   - Immer nur eine Frage, mit einem Vorschlag zum Bestätigen, aber nur aus einer Quelle oder dem Bestand, und nenne sie.
     Gibt es keine, stell die Frage offen.
   - „Weiß ich nicht“ wird [OFFEN: Frage · klärt: ROLLE].
   - Was die Person nur vermutet oder was strittig ist, wird keine Regel, sondern [OFFEN] oder [WIDERSPRUCH].
4. **Themenliste vorschlagen:** je Datei eine Zeile mit Dateiname, einem Satz Inhalt und den Quellen. Drei bis fünf Dateien
   für den Anfang. Schreib erst nach dem Ja der Person.
5. **Dateien schreiben** nach der Vorlage: Kopf mit `beschreibung`, `geprueft` und `baut_auf`; an jeder Aussage eine
   Quellenmarke, für Antworten der Person [Ansage ROLLE, TT.MM.JJJJ] mit der Rolle der Person, die gerade antwortet; unten
   „Siehe auch“ und „Quellen“.
   - `geprueft` setzt du nur auf heute, wenn die Person der Besitzer des Bereichs ist. Sonst bleibt es leer, und oben in
     der Antwort steht: „Freigabe durch BESITZER offen“.
   - Was du selbst formulierst (z. B. einen Beispielsatz), ist keine Ansage: Markier es als [OFFEN: Vorschlag des Agenten,
     bestätigen · klärt: ROLLE] oder lass es weg.
6. **Nicht hinein:** Kunden- und Personendaten, Mails, Gesprächsinhalte, Preise oder Bestände, die ein Tool führt,
   Vertrauliches (`regeln/nie-in-die-wissensbasis.md`). Sag nur, wo so etwas liegt; das kommt in die Landkarte.
7. **Abschluss:** Index-Zeilen, neue Landkarten-Orte, Testfragen. Lass den Prüfer (Skill `pruefer`) die Dateien gegen
   „Fertig heißt …“ prüfen, bevor sie in die Wissensbasis gehen. Je neuer Datei eine Zeile in `kontext/log.md`
   („JJJJ-MM-TT · interview | Thema → Datei“). Eintrag ins Logbuch: „Bereich [BEREICH] eingepflegt: n Dateien“.

## Fertig heißt …
- [ ] Jede Aussage in jeder Datei hat eine Quellenmarke; Aussagen ohne Quelle stehen als [OFFEN].
- [ ] Jede Datei hat `beschreibung` (höchstens 200 Zeichen), „Siehe auch“ und „Quellen“; `geprueft` nur, wenn der Besitzer selbst bestätigt hat.
- [ ] Jede [Ansage …] stammt von der Person, die sie gesagt hat; eigene Formulierungen des Agenten sind als [OFFEN] markiert.
- [ ] Keine Datei ist länger als 150 Zeilen.
- [ ] Keine Kunden- oder Personendaten, keine Beträge je Kunde (Suche nach @, €, Telefonnummern: 0 Treffer).
- [ ] Je Datei eine Testfrage mit erwarteter Datei.
- [ ] Je neuer Datei ist eine Zeile für `kontext/log.md` ausgegeben.
- [ ] Prüfer-Urteil liegt vor; Offenes steht oben in der Antwort.
- Beleg: die Dateien, die Testfragen, das Prüfer-Urteil.

## Stolperfallen
- Der Agent fragt ab, was schon in den Quellen steht: Schritt 1 und 2 nicht überspringen.
- Eine Vermutung der Person wird als Regel aufgeschrieben: Vermutetes ist [OFFEN], bis jemand entscheidet.

## Gute Beispiele
- „Bring den Bereich Service ins Wissen, hier ist unser Service-Handbuch“ → Stand in fünf Zeilen, sechs Fragen, Themenliste
  mit vier Dateien (Annahme von Anfragen, Reaktionszeiten, Eskalation, Ersatzteile), zwei [OFFEN].
