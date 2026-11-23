# Die Vorlagen: dein Betriebssystem zum Ausfüllen

Dieser Ordner ist die Vorlage für das KI-Betriebssystem deiner Firma. Kopier ihn, ersetze die Platzhalter und leg die
Dateien dorthin, wo dein KI-Tool sie liest. Dazu kommen die Skills aus [../3-skills/](../3-skills/README.md): In eurem
Betriebssystem liegen sie im Ordner `skills/`, ihre Prüffälle getrennt davon in `pruef-faelle/`. So sieht es auch das
ausgefüllte Beispiel in [../5-beispiel/](../5-beispiel/).

**Am einfachsten:** Lass dich vom Skill [betriebssystem-einrichten](../3-skills/betriebssystem-einrichten/SKILL.md) führen.
Er fragt dich nacheinander alles ab, füllt die Dateien aus und sagt dir, wo jede in deinem Tool hinkommt.

## Was wo liegt
| Datei oder Ordner | Was es ist | Baustein |
| --- | --- | --- |
| [AGENTS.md](AGENTS.md) | Kern-Anweisung: gilt für alle, liest der Agent immer zuerst | Agent |
| [persoenliche-anweisung.md](persoenliche-anweisung.md) | Rolle, Ziele, Stil einer Person; liegt nur bei ihr | Agent |
| [kontext/](kontext/) | Firmenwissen: Index, Landkarte, ein Ordner je Bereich, eine Datei je Thema, Stimme der Firma, Verlauf (`log.md`), Rohdaten (`_quellen/`) | Wissensbasis |
| `skills/` (aus [../3-skills/](../3-skills/README.md)) | Anleitungen für wiederkehrende Aufgaben, je Skill ein Ordner mit `SKILL.md` | Skills |
| `pruef-faelle/` (aus [../3-skills/_pruef-faelle/](../3-skills/_pruef-faelle/)) | Testfälle je Skill, bewusst außerhalb der Skill-Ordner | Skills |
| [regeln/](regeln/) | Ampel, Freigaben, Sicherheit, was nie hineindarf, Anbieter-Check, Sperren | Regeln |
| [automatisierungen/](automatisierungen/) | Auftrag je Automatisierung, Freischalt-Gate, Freigabe-Katalog, Meldungen, Takt | Automatisierungen |
| [lernschleife/](lernschleife/) | Korrekturen einordnen, Logbuch, Wissen pflegen, Wochen-Auswertung, Mess-Fälle, OS-Check | Lernschleife |

Was die Bausteine bedeuten, erklärt [../1-konzept/README.md](../1-konzept/README.md). Wo jede Datei in deinem Tool hinkommt, steht in
[../2-werkzeuge/](../2-werkzeuge/).

## Regeln für alle Vorlagen
- Ersetze alles in `[eckigen Klammern]`. Die Marken `[OFFEN: …]` und `[WIDERSPRUCH: …]` bleiben stehen: Sie zeigen Lücken
  und offene Entscheidungen.
- Jeder Block `<!-- Ausfüllhilfe … -->` erklärt die Vorlage. Lösch ihn, wenn du fertig bist.
- Fang klein an: Kern-Anweisung, ein Bereich mit drei bis fünf Dateien, ein Skill, die Ampel. Der Rest kommt, wenn das läuft.
- Was nicht hineindarf: [regeln/nie-in-die-wissensbasis.md](regeln/nie-in-die-wissensbasis.md).
