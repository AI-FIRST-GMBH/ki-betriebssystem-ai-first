# Beispiel: Musterwerk GmbH

Die Musterwerk GmbH ist **erfunden**. Sie zeigt, wie die [Vorlagen](../4-vorlagen/README.md) ausgefüllt aussehen. Alle Namen,
Rollen, Orte und Abläufe sind ausgedacht; Ähnlichkeiten mit echten Firmen sind Zufall.

**Steckbrief:** Hersteller von Förderanlagen für Lager und Logistik, etwa 180 Mitarbeitende, Kunden im DACH-Raum. Das Team
arbeitet mit Microsoft Copilot und einem geteilten Agenten „Musterwerk-Assistent“, gebaut in Copilot Studio, weil nur
dort ein Agent Entwürfe und CRM-Notizen anlegen kann. Das Wissen liegt in einer SharePoint-Bibliothek „KI-Wissensbasis“.
Pilotgruppe: Vertriebsinnendienst und Service.

Hier im Repository liegen die Dateien als Markdown, damit du sie lesen kannst. In SharePoint liegen sie als Word-Dateien
(`.docx`), und Kern-Anweisung, Index und ⛔-Grenzen stehen in den Instructions des Agenten. Warum: siehe
[../2-werkzeuge/copilot.md](../2-werkzeuge/copilot.md).

## Was hier ausgefüllt ist
| Datei | Vorlage |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Kern-Anweisung |
| [persoenliche-anweisung.md](persoenliche-anweisung.md) | Persönliche Anweisung der Leiterin Vertriebsinnendienst |
| [kontext/index.md](kontext/index.md) | Haupt-Index |
| [kontext/landkarte.md](kontext/landkarte.md) | Landkarte |
| [kontext/firma/](kontext/firma/index.md) | Bereich Firma mit Steckbrief |
| [kontext/vertrieb/](kontext/vertrieb/index.md) | Bereich Vertrieb mit Regeln für Angebote |
| [regeln/sperren-checkliste.md](regeln/sperren-checkliste.md) | Sperren-Checkliste |
| [skills/angebot-vorbereiten/SKILL.md](skills/angebot-vorbereiten/SKILL.md) | ein fertiger Skill |
| [pruef-faelle/angebot-vorbereiten.md](pruef-faelle/angebot-vorbereiten.md) | Prüffälle dazu |
| [automatisierungen/service-anfragen.md](automatisierungen/service-anfragen.md) | Auftrag einer Automatisierung (Status: Entwurf) |
| [automatisierungen/wissen-einsammeln.md](automatisierungen/wissen-einsammeln.md) | Auftrag „Wissen einsammeln“, die empfohlene erste Automatisierung (Status: Entwurf) |
| [lernschleife/logbuch.md](lernschleife/logbuch.md) | Logbuch mit Beispiel-Einträgen |

Die übrigen Vorlagen (Ampel in voller Länge, Freigabe-Regeln, Sicherheit, OS-Check …) füllt ihr genauso aus.
