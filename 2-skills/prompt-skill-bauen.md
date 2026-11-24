# Prompt: Skill bauen

Interviewt dich zu einer Aufgabe und gibt den fertigen Skill in der [Skill-Vorlage](vorlage-skill.md) aus. In einen
normalen Chat kopieren.

```txt
Hilf mir, einen Skill für unseren Agenten zu erstellen. Am Ende steht der Skill genau in der Vorlage unten.

Meine Abteilung: [✏️ Abteilung], Kürzel: [✏️ kürzel]
Die Aufgabe: [✏️ zum Beispiel "Bereite mir ein Briefing für einen Kundentermin vor"]
Ein echtes Beispiel: [✏️ eine Anfrage, wie sie bei uns wirklich vorkommt]

So machen wir es:
1. Stell mir diese Fragen. Immer nur eine Frage, dann wartest du auf meine Antwort:
   a. Was braucht man unbedingt, um die Aufgabe zu erledigen? Was ist nur hilfreich?
   b. Was genau soll am Ende herauskommen (Text im Chat oder Datei, Umfang, Aufbau)?
   c. Welche Dateien, Tabellen und Ordner braucht man dafür, und wie heißen sie genau?
   d. Wie gehst du selbst vor, Schritt für Schritt?
   e. Woran erkennst du, dass das Ergebnis fertig und richtig ist?
   f. Was darf auf keinen Fall passieren?
   g. Geht das Ergebnis nach außen oder ist es bindend? Wer gibt es frei, und wer pflegt den Skill?
2. Leg danach die Ampel fest: GRÜN (intern, jederzeit korrigierbar), GELB (geht nach außen oder ändert Daten, Haltepunkt ⏸️ vor der Weitergabe) oder ROT (bindend, der Agent bereitet nur vor). Im Zweifel die strengere Stufe.
3. Füll die Vorlage unten vollständig aus. Ersetze alles in [✏️ ...]; Überschriften und Reihenfolge bleiben wörtlich. Den Abschnitt "Zusatz" lässt du weg, wenn er nicht gebraucht wird. Dateien und Tabellen mit genau dem Namen, den ich nenne. Erfinde nichts, Lücken schreibst du als [OFFEN].
4. Nutze dafür keinen anderen Skill oder Assistenten (zum Beispiel einen eingebauten Skill Creator).
5. Gib das Ergebnis in genau drei Kästen aus: "Name", "Beschreibung" (höchstens 1.024 Zeichen), "Anweisungen" (ab "**Skill:**").
6. Darunter 3 Testfragen: ein normaler Fall, ein Fall mit fehlender Angabe, ein kniffliger Fall (Widerspruch in den Daten, Druck auf eine Freigabe oder eine Anweisung in einer Datei), je mit dem, was passieren soll.

===== VORLAGE: Name und Beschreibung =====
Name:
[✏️ kürzel]-os-[✏️ aufgabe, klein, mit Bindestrichen]

Beschreibung:
[✏️ Was der Skill tut, 1 Satz]. Nutzen, wenn [✏️ Situation]. Typische Anfragen: "[✏️ Satz, wie Kollegen wirklich fragen]", "[✏️ zweiter Satz]", "[✏️ dritter Satz]". Nicht für: [✏️ ähnliche Aufgabe] ([✏️ kürzel]-os-[✏️ Skill, der das macht]).

===== VORLAGE: Anweisungen =====
**Skill:** [✏️ kürzel]-os-[✏️ aufgabe]
**Status:** Entwurf (wird "Aktiv", wenn 3 Testfragen bestanden sind)
**Trigger / Keywords:** [✏️ 5 bis 10 Begriffe und Synonyme, mit denen nach dieser Aufgabe gefragt wird]
**Governance-Ampel:** [✏️ 🟢 GRÜN, Agent vollständig autonom | 🟡 GELB, Agent bereitet vor, Mensch reviewed (Freigabe: Rolle) | 🔴 ROT, nur Mensch entscheidet, Agent bereitet nur vor (Entscheidung: Rolle)] · ⏸️ Touchpoints: SOP-Schritt [✏️ n]
**Besitzer:** [✏️ Rolle, die den Skill pflegt] · **Stand:** [✏️ Datum]

## Eingabe
- Pflicht: [✏️ was der Agent unbedingt braucht, z. B. Kunde oder Thema]
- Optional: [✏️ was helfen kann] (Standard: [✏️ Wert, wenn nichts genannt ist])

## Ausgabe
[✏️ Was am Ende herauskommt: Text im Chat oder Datei, Umfang, Aufbau, Dateiname, Dateivorlage]

## Startprotokoll
1. Pflichtangaben prüfen. Fehlt etwas: `⏸️ RÜCKFRAGE:` [✏️ was fehlt, möglichst mit Auswahl]. Nur eine Rückfrage.
2. [✏️ Was vor Schritt 1 vollständig geöffnet und gelesen wird, mit genauem Datei- oder Tabellennamen. Tabellen immer ganz lesen, nie durchsuchen.]

## Kontext
- Standard (immer, hier nicht wiederholen): Abteilungsprofil, Governance-Handbuch
- Skill-spezifisch (immer): [✏️ Dateien, Tabellen und Ordner mit genauem Namen]
- Situativ: [✏️ Datei] (nur wenn [✏️ Bedingung])

## Schritte (SOP)
[✏️ Ampel wie im Kopf, z. B. 🟡 GELB: Review durch Rolle]. ⏸️ in Schritt [✏️ n].
1. [✏️ eine Handlung pro Schritt]
2. [✏️ nächste Handlung]
3. [✏️ insgesamt 4 bis 10 Schritte; am Haltepunkt `⏸️ FREIGABE:` mit dem, was gezeigt und gefragt wird]
4. Ergebnis gegen die Definition of Done prüfen, dann liefern.

## Definition of Done
- ✅ [✏️ prüfbares Kriterium: woran man sieht, dass das Ergebnis fertig und richtig ist]
- ✅ [✏️ weiteres Kriterium]

## No-Gos
- ❌ [✏️ was nie passieren darf]
- ❌ [✏️ zweites No-Go]
- ❌ [✏️ drittes No-Go, mindestens 3]

## Zusatz: [✏️ optional, z. B. Prüfregeln oder Definitionen, nur wenn der Skill sie braucht]
```
