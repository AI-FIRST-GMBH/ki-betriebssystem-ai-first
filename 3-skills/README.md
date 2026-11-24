# Skills

Ein Skill ist eine schriftliche Anleitung für eine wiederkehrende Aufgabe, mit prüfbaren Kriterien („Fertig heißt …“).
Jeder Skill ist ein Ordner mit einer Datei `SKILL.md` im offenen Standard, den Claude, ChatGPT, Langdock und andere Tools
lesen. Wie ein Skill in dein Tool kommt, steht auf deiner Seite in [../2-werkzeuge/](../2-werkzeuge/).

| Skill | Wofür | Du sagst zum Beispiel |
| --- | --- | --- |
| [betriebssystem-einrichten](../SKILL.md) | führt Schritt für Schritt durch den Aufbau des ganzen Systems; liegt als `SKILL.md` im Hauptordner, damit das ganze Repository als ZIP der Skill ist | „Richte unser KI-Betriebssystem ein“ |
| [bereich-interview](bereich-interview/SKILL.md) | bringt einen Bereich (z. B. Vertrieb) per Interview in die Wissensbasis | „Frag mich zu unserem Service-Bereich aus“ |
| [wissen-einpflegen](wissen-einpflegen/SKILL.md) | pflegt eine neue Ansage oder ein Dokument mit Quelle ein | „Pflege das ein: …“, „Fürs Wiki: …“ |
| [skill-bauen](skill-bauen/SKILL.md) | macht aus einer wiederkehrenden Aufgabe einen neuen Skill mit Prüffällen | „Mach daraus einen Skill“ |
| [pruefer](pruefer/SKILL.md) | prüft ein Ergebnis unabhängig gegen „Fertig heißt …“, mit Beleg | „Lass das gegenlesen“ |

**Eigene Skills:** Die Vorlage für einen neuen Skill ist [vorlage-skill.md](vorlage-skill.md), die für seine Prüffälle
[vorlage-pruef-faelle.md](vorlage-pruef-faelle.md). Am einfachsten baust du beides mit dem Skill `skill-bauen`.

**Prüffälle:** Zu jedem Skill gibt es Testfälle in [_pruef-faelle/](_pruef-faelle/). Sie liegen bewusst getrennt:
Gib sie deinem KI-Tool nicht als Wissen und lade sie nicht mit dem Skill hoch, sonst liest der Agent die erwarteten
Antworten mit.

**In eurem Betriebssystem** liegen die Skills und die beiden Vorlagen im Ordner `skills/`, die Prüffälle in `pruef-faelle/`, neben den Vorlagen
aus [../4-vorlagen/](../4-vorlagen/README.md). Darauf beziehen sich die Pfade in den Skills.
