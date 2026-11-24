# Skill-Vorlage

## Name

```txt
[✏️ kürzel]-os-[✏️ aufgabe, klein, mit Bindestrichen]
```

## Beschreibung

```txt
[✏️ Was der Skill tut, 1 Satz]. Nutzen, wenn [✏️ Situation]. Typische Anfragen: "[✏️ Satz, wie Kollegen wirklich fragen]", "[✏️ zweiter Satz]", "[✏️ dritter Satz]". Nicht für: [✏️ ähnliche Aufgabe] ([✏️ kürzel]-os-[✏️ Skill, der das macht]).
```

## Anweisungen

```txt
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

Den Prompt, der diese Vorlage im Interview für dich ausfüllt, findest du in [prompt-skill-bauen.md](prompt-skill-bauen.md).
